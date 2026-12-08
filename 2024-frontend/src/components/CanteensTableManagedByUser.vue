<script setup>
import { computed } from "vue"
import { storeToRefs } from "pinia"
import { useStoreCampaignDates } from "@/stores/campaignDates.js"
import urlService from "@/services/urls.js"
import canteensTableService from "@/services/canteensTable.js"
import AppRawHTML from "@/components/AppRawHTML.vue"
import AppDropdownMenu from "@/components/AppDropdownMenu.vue"
import AppBadgeDiagnostic from "@/components/AppBadgeDiagnostic.vue"
import AppBadgeCanteen from "@/components/AppBadgeCanteen.vue"

/* Settings */
const props = defineProps(["canteens"])
const lastYear = window.TELEDECLARATION_YEAR
const minPagination = 50

/* Campaign */
const campaignDatesStore = useStoreCampaignDates()
const { currentCampaignIsOpen } = storeToRefs(campaignDatesStore)
const canteenLinkName = computed(() => currentCampaignIsOpen.value ? "GestionnaireCantineTeledeclarationEnCours" : "GestionnaireCantine")

/* Table */
const showPagination = computed(() => props.canteens.length > minPagination)
const header = [
  {
    key: "name",
    label: "Nom de la cantine",
    headerAttrs: { class: "fr-col-3" },
  },
  {
    key: "type",
    label: "Type",
    headerAttrs: { class: "fr-col-3" },
  },
  {
    key: "siret",
    label: "SIRET / SIREN",
    headerAttrs: { class: "fr-col-1" },
  },
  {
    key: "city",
    label: "Commune </br> (code postal)",
    headerAttrs: { class: "fr-col-2" },
  },
  {
    key: "diagnostic",
    label: `Bilan ${lastYear}`,
    headerAttrs: { class: "fr-col-1" },
  },
  {
    key: "actions",
    label: "",
    headerAttrs: { class: "fr-col-2" },
  },
]

const rows = computed(() => {
  const rows = []
  props.canteens.forEach((canteen) => {
    const name = canteensTableService.getNameInfos(canteen)
    const siret = canteensTableService.getSiretOrSirenInfos(canteen)
    const city = canteen.productionType !== "groupe" ? canteensTableService.getCityInfos(canteen) : ""
    const type = { isGroupe: canteen.productionType === "groupe", groupe: canteen.groupe }
    const diagnostic = canteensTableService.getDiagnosticInfos(canteen)
    const actions = getDropdownLinks(canteen)

    rows.push({
      name,
      type,
      siret,
      city,
      diagnostic,
      actions,
    })
  })
  return rows
})

const getDropdownLinks = (canteen) => {
  const canteenUrlComponent = urlService.getCanteenUrl(canteen)
  const canteenIsGroupe = canteen.productionType === "groupe"
  const links = [
    {
      label: "Modifier l'établissement",
      to: { name: canteenIsGroupe ? "GestionnaireCantineGroupeModifier" : "GestionnaireCantineRestaurantModifier", params: { canteenUrlComponent: canteenUrlComponent } },
    },
    {
      label: "Ajouter des achats",
      to: { name: "PurchasesHome" },
    },
    {
      label: "Gérer les gestionnaires",
      to: { name: "GestionnaireCantineGestionnaires", params: { canteenUrlComponent: canteenUrlComponent } },
    },
  ]

  if (canteen.productionType === "groupe") {
    links.push({
      to: { name: "GestionnaireCantineGroupe", params: { canteenUrlComponent: canteenUrlComponent } },
      label: "Gérer les cantines du groupe",
    })
  }
  return links
}
</script>
<template>
  <DsfrDataTable
    title="Vos cantines"
    no-caption
    class="ma-cantine--table-wrap canteens-table-managed-by-user"
    :headers-row="header"
    :rows="rows"
    :pagination="showPagination"
    :pagination-options="[minPagination, 100, 200]"
    :rows-per-page="minPagination"
    pagination-wrapper-class="ma-cantine--table-pagination fr-mt-4w"
  >
    <template #header="{ label }">
      <AppRawHTML :html="label" />
    </template>
    <template #cell="{ colKey, cell }">
      <template v-if="colKey === 'name'">
        <p>
          <router-link
            :to="{ name: canteenLinkName, params: { canteenUrlComponent: cell.url } }"
            class="fr-text-title--blue-france fr-text--bold"
          >
            {{ cell.name }}
          </router-link>
        </p>
        <p v-if="cell.satellitesCountSentence" class="fr-text-title--blue-france fr-mb-0 fr-text--sm">
          <VIcon name="ri-node-tree" class="fr-pb-0-5v" />
          <router-link :to="{ name: 'GestionnaireCantineGroupe', params: { canteenUrlComponent: cell.url } }">
            {{ cell.satellitesCountSentence }}
          </router-link>
        </p>
      </template>
      <template v-else-if="colKey === 'type'">
        <AppBadgeCanteen :canteen="cell" :no-badge="true" />
      </template>
      <template v-else-if="colKey === 'diagnostic'">
        <router-link
          v-if="cell.button"
          :to="{
            name: cell.button.name,
            params: { canteenUrlComponent: cell.button.canteenUrlComponent },
          }"
          class="ma-cantine--unstyled-link"
        >
          <DsfrButton
            v-if="cell.button"
            :label="cell.button.label"
            :icon="cell.button.icon"
            size="small"
            class="fr-mr-1v"
            :[cell.button.type]="true"
          />
        </router-link>
        <AppBadgeDiagnostic v-else :action="cell.action" />
      </template>
      <template v-else-if="colKey === 'actions'">
        <div class="fr-grid-row fr-grid-row--right">
          <AppDropdownMenu label="Paramètres" icon="fr-icon-settings-5-line" :links="cell" size="small" />
        </div>
      </template>
      <template v-else>
        <p class="fr-text--xs">{{ cell }}</p>
      </template>
    </template>
  </DsfrDataTable>
</template>

<style lang="scss">
.canteens-table-managed-by-user {
  // Bilan : to avoid button or badge on 2 lines
  th:nth-child(5),
  td:nth-child(5) {
    padding-right: 0 !important;
  }
}
</style>
