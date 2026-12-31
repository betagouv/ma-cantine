<script setup>
import { ref, computed, onMounted } from "vue"
import { useRoute, useRouter } from "vue-router"
import { computedAsync } from "@vueuse/core"
import { storeToRefs } from "pinia"
import { useRootStore } from "@/stores/root"
import { useStoreInvitations } from "@/stores/invitations.js"
import documentation from "@/data/documentation.json"
import canteenService from "@/services/canteens.js"
import canteensTableService from "@/services/canteensTable.js"
import GestionnaireGuides from "@/components/GestionnaireGuides.vue"
import GestionnaireEmptyCanteen from "@/components/GestionnaireEmptyCanteen.vue"
import CanteensTableManagedByUser from "@/components/CanteensTableManagedByUser.vue"
import CanteenModalExport from "@/components/CanteenModalExport.vue"
import AppDropdownMenu from "@/components/AppDropdownMenu.vue"
import AppInvitationCard from "@/components/AppInvitationCard.vue"
import CanteenModalInvitation from "@/components/CanteenModalInvitation.vue"
import AppLoader from "@/components/AppLoader.vue"
import AppJeDonneMonAvis from "@/components/AppJeDonneMonAvis.vue"
import FilterByBase from "@/components/FilterByBase.vue"

/* DATA */
const store = useRootStore()
const lastYear = window.TELEDECLARATION_YEAR
const isLoading = ref(true)
const forceRenderCanteens = ref(0)

/* EMAIL CONFIRMATION */
// the user is redirected here with this parameter after clicking on the link of the confirmation email
const route = useRoute()
const router = useRouter()
onMounted(() => {
  if (route.query["email-confirme"] !== "true") return
  store.notify({
    title: "Adresse email confirmée",
    status: "success",
    message: "Votre adresse email est confirmée, vous êtes maintenant connecté.",
  })
  const query = { ...route.query }
  delete query["email-confirme"]
  router.replace({ query })
})

/* BUTTON */
const links = [
  {
    to: { name: "GestionnaireCantineRestaurantAjouter" },
    label: "Ajouter une cantine",
  },
  {
    to: { name: "GestionnaireCantineGroupeAjouter" },
    label: "Ajouter un groupe",
  },
  {
    to: { name: "GestionnaireImport" },
    label: "Importer des données",
  },
  {
    emitEvent: 'clickExport',
    label: "Exporter des données",
  }
]

const modalExportOpened = ref(false)
const clickDropdownMenu = (emitEvent) => {
  if (emitEvent === 'clickExport') modalExportOpened.value = true
}

/* INVITATIONS */
const { receivedInvitationsPending } = storeToRefs(useStoreInvitations())
const invitationSelected = ref(null)
const showInvitationModal = ref(false)

const invitedCanteenAction = computed(() => {
  const invitedCanteenId = invitationSelected.value?.invitedCanteen.id
  return allCanteens.value.find((canteen) => canteen.id === invitedCanteenId)?.action
})

const openInvitationModal = (invitation) => {
  invitationSelected.value = invitation
  showInvitationModal.value = true
}

/* SEARCH AND FILTERS */
const search = ref()
const filterTeledeclaration = ref('')

/* CANTEENS */
const allCanteens = computedAsync(async () => {
  forceRenderCanteens.value // force update of the canteens list
  const allCanteens = await canteenService.fetchCanteensActions(lastYear)
  const canteensGroup = allCanteens.filter((canteen) => canteen.productionType === "groupe").map((canteen) => canteen.id)
  const canteensSatFiltered = allCanteens.filter((canteen) => {
    const inMyGroup = canteensGroup.includes(canteen.groupe) // satellite or site
    return inMyGroup ? false : true
  })
  isLoading.value = false
  return canteensSatFiltered  // Always hide the canteens of my groupes on this page
}, [])

const canteensGroup = computed(() => {
  const count = allCanteens.value.filter((canteen) => canteen.productionType === "groupe").length
  const title = count > 1 ? `Vos ${count} cuisines centrales ont été transformées en groupes` : "Votre cuisine centrale a été transformée en groupe"
  return {
    displayBanner: count > 0,
    count,
    title,
  }
})

const canteenSentence = computed(() => {
  const count = canteensTable.value.length
  if (count === 0 && !tableIsEmpty.value) return "vous n'avez pas encore de cantine"
  else if (count === 0 && tableIsEmpty.value) return "0 cantine"
  else if (count === 1) return "1 cantine"
  return `${count} cantines`
})

const canteensTable = computed(() => {
  let canteensToDisplay = [...allCanteens.value]
  if (search.value) canteensToDisplay = canteensTableService.searchCanteens(search.value, canteensToDisplay, { searchById: false })
  if (filterTeledeclaration.value) {
    const teledeclarationFilterValue = filterTeledeclaration.value === '1'
    canteensToDisplay = canteensTableService.filterCanteensByTeledeclaration(teledeclarationFilterValue, canteensToDisplay)
  }
  return canteensToDisplay
})

const tableIsEmpty = computed(() => {
  const hasFilterOrSearchActive = search.value || filterTeledeclaration.value
  const noCanteenToDisplay = canteensTable.value.length === 0
  return hasFilterOrSearchActive && noCanteenToDisplay
})
</script>

<template>
  <section class="fr-grid-row">
    <h1 class="fr-col-12 fr-col-md-6">Bienvenue dans votre espace, {{ store.loggedUser.firstName }}</h1>
    <div class="fr-col-12 fr-col-md-6 fr-grid-row fr-grid-row--right fr-grid-row--top">
      <AppDropdownMenu label="Gérer mes cantines" :links="links" size="medium" @click="clickDropdownMenu" />
    </div>
  </section>
  <DsfrAlert v-if="canteensGroup.displayBanner > 0" :title="canteensGroup.title" class="fr-mb-4w">
    <p>Vous pouvez requalifier vos groupes directement depuis ce tableau de bord, <a :href="documentation.groupesRestaurantsSatellites" target="_blank">découvrez comment faire</a></p>
  </DsfrAlert>
  <section v-if="receivedInvitationsPending.length > 0" class="fr-mb-4w">
    <AppInvitationCard
      v-for="invitation in receivedInvitationsPending"
      :key="invitation.id"
      :invitation="invitation"
      @answer="openInvitationModal(invitation)"
      class="fr-mb-1w"
    />
  </section>
  <AppLoader v-if="isLoading" class="fr-mb-4w" />
  <section v-else>
    <GestionnaireEmptyCanteen v-if="store.canteenPreviews.length === 0" />
    <div v-else>
      <div class="fr-grid-row">
        <div class="fr-col-12 fr-col-md-6">
          <p class="fr-mb-0 fr-text--lead">{{ canteenSentence }}</p>
        </div>
        <div class="fr-col-12 fr-col-md-6 fr-grid-row fr-grid-row--middle fr-grid-row--right">
          <FilterByBase label="Filtrer par" class="fr-mr-1w" :number="filterTeledeclaration ? 1 : null" :widthAuto="true">
            <p class="fr-mb-2w">Statut du bilan</p>
            <DsfrRadioButtonSet
              v-model="filterTeledeclaration"
              :options="[{ label: 'Bilan télédéclaré', value: '1'}, { label: 'Bilan non télédéclaré', value: '0'}]"
              class="ma-cantine--white-space-nowrap"
              small
            />
            <div v-if="filterTeledeclaration" class="fr-grid-row fr-grid-row--center fr-mt-2w">
              <DsfrButton
                icon="fr-icon-close-circle-line"
                @click="filterTeledeclaration = null"
                size="small"
                tertiary
              >
                Désélectionner
              </DsfrButton>
            </div>
          </FilterByBase>
          <DsfrSearchBar
            v-model="search"
            label="Rechercher"
            button-text="Rechercher"
            placeholder="Chercher un établissement par nom, siret ou siren"
            class="ma-cantine--flex-grow"
          />
        </div>
      </div>
      <p class="fr-mt-2w fr-mb-4w" v-if="tableIsEmpty">
        Aucun résultat trouvé pour
        <span v-if="search">la recherche « {{ search }} »</span>
        <span v-if="search && filterTeledeclaration"> et </span>
        <span v-if="filterTeledeclaration">un « bilan {{ filterTeledeclaration === '1' ? 'télédéclaré' : 'non télédéclaré' }} »</span>
      </p>
      <CanteensTableManagedByUser v-else :canteens="canteensTable" />
    </div>
  </section>
  <section class="ma-cantine--bg-blue fr-py-4w">
    <GestionnaireGuides />
  </section>
  <AppJeDonneMonAvis
    url="https://jedonnemonavis.numerique.gouv.fr/Demarches/3661?button=4069"
    title="Qu'avez-vous pensé de la page Tableau de bord ?"
  />
  <CanteenModalInvitation
    :opened="showInvitationModal"
    :invitation="invitationSelected"
    :canteen-action="invitedCanteenAction"
    @close="showInvitationModal = false"
    @accept="forceRenderCanteens++"
  />
  <CanteenModalExport :opened="modalExportOpened" @close="modalExportOpened = false" />
</template>
