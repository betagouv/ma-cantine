<script setup>
import { ref, onMounted } from "vue"
import { useRoute } from "vue-router"
import { storeToRefs } from "pinia"
import { useStoreCanteen } from "@/stores/canteen.js"
import { useStoreTeledeclaration } from "@/stores/teledeclaration.js"
import { useRootStore } from "@/stores/root"
import invitationsData from "@/data/invitations.json"
import canteenService from "@/services/canteens.js"
import invitationsService from "@/services/invitations.js"
import GestionnaireSidebarTitle from "@/components/GestionnaireSidebarTitle.vue"
import CanteensTableSearch from "@/components/CanteensTableSearch.vue"
import CanteensTableSatellites from "@/components/CanteensTableSatellites.vue"
import CanteensTableInvitations from "@/components/CanteensTableInvitations.vue"
import CanteenModalSatelliteAdd from "@/components/CanteenModalSatelliteAdd.vue"
import CanteenModalSatelliteRemove from "@/components/CanteenModalSatelliteRemove.vue"

const props = defineProps(["tab"])

/* Store */
const route = useRoute()
const canteenStore = useStoreCanteen()
const { canteenInformations } = storeToRefs(canteenStore)
const teledeclarationStore = useStoreTeledeclaration()
const rootStore = useRootStore()
const modalAddSatelliteOpened = ref(false)
const modalRemoveSatelliteOpened = ref(false)
const satelliteToRemove = ref()

/* Satellites  */
const satellites = ref([])
const satellitesDisplayed = ref([])

const updateSatellites = () => {
  canteenService.fetchSatellites(canteenInformations.value.id).then((response) => {
    satellites.value = response
  })
}
onMounted(() => updateSatellites())

const onSatellitesChanged = () => {
  updateSatellites()
  canteenStore.refreshStore()
  teledeclarationStore.refreshStore()
}

/* Invited canteens */
const invitedCanteens = ref([])
const invitedCanteensDisplayed = ref([])

const updateInvitedCanteens = () => {
  invitationsService.getGroupInvitations(canteenInformations.value.id).then((response) => {
    if (!Array.isArray(response)) return rootStore.notifyServerError(response)
    invitedCanteens.value = response
      .filter((invitation) => invitation.status !== invitationsData.status.accepted)
      .map((invitation) => ({
        ...invitation.invitedCanteen,
        invitationId: invitation.id,
        invitationStatus: invitation.status,
        invitationCreationDate: invitation.creationDate,
        isManagedByUser: rootStore.canteenPreviews.some((canteen) => canteen.id === invitation.invitedCanteen.id),
      }))
  })
}
onMounted(() => updateInvitedCanteens())

const showModalRemoveSatellite = (satellite) => {
  satelliteToRemove.value = satellite
  modalRemoveSatelliteOpened.value = true
}

/* Tabs */
const tabTitles = [
  { title: "Cantines du groupe", tabId: "tab-cantines-groupe", panelId: "panel-cantines-groupe" },
  { title: "Cantines invitées", tabId: "tab-cantines-invitees", panelId: "panel-cantines-invitees" },
]
const forcedTabIndex = tabTitles.findIndex((tab) => tab.tabId === `tab-${props.tab}`)
const selectedTab = ref(forcedTabIndex === -1 ? 0 : forcedTabIndex)
</script>
<template>
  <div class="gestionnaire-cantine-groupe">
    <GestionnaireSidebarTitle :title="route.meta.title">
      <DsfrButton primary label="Ajouter une cantine au groupe" icon="fr-icon-add-circle-fill" @click="modalAddSatelliteOpened = true" />
    </GestionnaireSidebarTitle>
    <p>
      En tant que gestionnaire du groupe, vous pouvez visualiser, ajouter et retirer des cantines déjà inscrites sur&nbsp;<em>ma&nbsp;cantine</em>.
    </p>
    <DsfrTabs v-model="selectedTab" tab-list-name="Cantines du groupe et cantines invitées" :tab-titles="tabTitles">
      <DsfrTabContent panel-id="panel-cantines-groupe" tab-id="tab-cantines-groupe">
      <DsfrAlert title-tag="p" :small="true" class="fr-mb-2w">
        Attention, vous pouvez modifier des cantines uniquement si vous êtes gestionnaire de ces cantines.
        Si ce n’est pas le cas : contactez le (ou les) gestionnaire(s) de la cantine concernée afin qu’il(s) vous invite(nt). Les cantines dont vous êtes gestionnaire sont soulignées et clicables.
      </DsfrAlert>
        <CanteensTableSearch :canteens="satellites" @filter="(canteens) => satellitesDisplayed = canteens" />
        <CanteensTableSatellites
          v-if="satellitesDisplayed.length > 0"
          :satellites="satellitesDisplayed"
          :groupe="canteenInformations"
          @updateSatellites="onSatellitesChanged"
          @showModalRemoveSatellite="showModalRemoveSatellite" />
      </DsfrTabContent>
      <DsfrTabContent panel-id="panel-cantines-invitees" tab-id="tab-cantines-invitees">
        <CanteensTableSearch :canteens="invitedCanteens" @filter="(canteens) => invitedCanteensDisplayed = canteens" />
        <CanteensTableInvitations
          v-if="invitedCanteensDisplayed.length > 0"
          :canteens="invitedCanteensDisplayed"
          @updateInvitations="updateInvitedCanteens" />
      </DsfrTabContent>
    </DsfrTabs>
    <CanteenModalSatelliteAdd
      :open="modalAddSatelliteOpened"
      :groupId="canteenInformations.id"
      :groupName="canteenInformations.name"
      @close="modalAddSatelliteOpened = false"
      @invitationSent="updateInvitedCanteens" />
    <CanteenModalSatelliteRemove
      v-if="satelliteToRemove"
      :opened="modalRemoveSatelliteOpened"
      :groupe="canteenInformations"
      :satellite="satelliteToRemove"
      @close="modalRemoveSatelliteOpened = false"
      @satelliteRemoved="onSatellitesChanged"
    />
  </div>
</template>

<style lang="scss">
.gestionnaire-cantine-groupe {
  &__table {
    .fr-select {
      width: 10rem !important;
    }

    tr td:first-child {
      white-space: normal !important;
    }
  }
}
</style>
