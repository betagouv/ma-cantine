<script setup>
import { computed } from "vue"
import { useRootStore } from "@/stores/root"
import { formatDate, formatSiretOrSiren } from "@/utils"
import canteensTableService from "@/services/canteensTable.js"
import invitationsService from "@/services/invitations.js"
import AppDropdownMenu from "@/components/AppDropdownMenu.vue"
import AppRawHTML from "@/components/AppRawHTML.vue"

/* Settings */
const minPagination = 50
const props = defineProps(["canteens"])
const emit = defineEmits(["updateInvitations"])
const store = useRootStore()
const showPagination = computed(() => props.canteens.length > minPagination)

/* Table */
const tableHeaders = [
  {
    key: "name",
    label: "Nom",
    headerAttrs: { class: "fr-col-3" },
  },
  {
    key: "siretSiren",
    label: "SIRET / SIREN",
    headerAttrs: { class: "fr-col-3" },
  },
  {
    key: "id",
    label: "ID",
    headerAttrs: { class: "fr-col-1" },
  },
  {
    key: "creationDate",
    label: "Envoyée le",
    headerAttrs: { class: "fr-col-1" },
  },
  {
    key: "status",
    label: "Statut",
    headerAttrs: { class: "fr-col-2" },
  },
  {
    key: "actions",
    label: "<span class=\"fr-sr-only\">Actions</span>",
    headerAttrs: { class: "fr-col-2" },
  },
]

const tableRows = computed(() => {
  return !props.canteens
    ? []
    : props.canteens.map((canteen) => {
        const name = canteensTableService.getSatelliteNameInfos(canteen)
        const canteenSiretOrSiren = canteensTableService.getSiretOrSirenInfos(canteen)
        const siretSiren = formatSiretOrSiren(canteenSiretOrSiren)
        const id = canteen.id
        const creationDate = canteen.invitationCreationDate ? formatDate(canteen.invitationCreationDate, { year: "numeric", month: "2-digit", day: "2-digit" }) : ""
        const status = getStatusBadge(canteen.invitationStatus)
        const actions = {
          links: getDropdownLinks(canteen),
          canteen,
        }

        return {
          name,
          siretSiren,
          id,
          creationDate,
          status,
          actions,
        }
      })
})

/* Status */
const getStatusBadge = (invitationStatus) => {
  switch (invitationStatus) {
    case "SENT":
      return { label: "En attente", type: "new" }
    case "DECLINED":
      return { label: "Déclinée", type: "error" }
    case "CANCELLED":
      return { label: "Annulée", type: "" } // neutral: DsfrBadge type defaults to "info"
    default:
      return null
  }
}

/* Actions */
const getDropdownLinks = (canteen) => {
  const actions = []
  // only pending invitations can be cancelled (the backend refuses the others)
  if (canteen.invitationStatus === "SENT") {
    actions.push({
      label: "Annuler",
      emitEvent: "cancelInvitation",
    })
  }
  return actions
}

const clickAction = (emitEvent, canteen) => {
  if (emitEvent === "cancelInvitation") cancelInvitation(canteen)
}

const cancelInvitation = (canteen) => {
  invitationsService
    .cancelInvitation(canteen.invitationId)
    .then((response) => {
      if (response.status === "error") return store.notifyServerError(response)
      store.notify({
        title: "Invitation annulée",
        message: `L'invitation envoyée à la cantine ${canteen.name} a été annulée.`,
        status: "success",
      })
      emit("updateInvitations")
    })
}
</script>

<template>
  <DsfrDataTable
    title="Cantines invitées"
    no-caption
    :headers-row="tableHeaders"
    :rows="tableRows"
    :sortable-rows="['name']"
    :pagination="showPagination"
    :pagination-options="[minPagination, 100, 200]"
    :rows-per-page="minPagination"
    pagination-wrapper-class="ma-cantine--table-pagination fr-mt-4w"
    class="ma-cantine--table-wrap ma-cantine--table-sort fr-mb-0"
  >
    <template #header="{ label }">
      <AppRawHTML :html="label" />
    </template>
    <template #cell="{ colKey, cell }">
      <template v-if="colKey === 'name'">
        <p class="fr-text-title--blue-france fr-text--bold">
          <router-link
            v-if="cell.isManagedByUser"
            :to="{ name: 'GestionnaireCantine', params: { canteenUrlComponent: cell.url } }"
          >
            {{ cell.canteen }}
          </router-link>
          <span v-else>
            {{ cell.canteen }}
          </span>
        </p>
      </template>
      <template v-else-if="colKey === 'status'">
        <DsfrBadge v-if="cell" :label="cell.label" :type="cell.type" small />
      </template>
      <template v-else-if="colKey === 'actions'">
        <div v-if="cell.links.length > 0" class="fr-grid-row fr-grid-row--right">
          <AppDropdownMenu label="Actions" :links="cell.links" size="small" @click="(event) => clickAction(event, cell.canteen)" />
        </div>
      </template>
      <template v-else>
        {{ cell }}
      </template>
    </template>
  </DsfrDataTable>
</template>
