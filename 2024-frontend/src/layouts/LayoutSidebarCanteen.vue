<script setup>
import { computed, ref } from "vue"
import { useRoute, RouterView, onBeforeRouteLeave } from "vue-router"
import { storeToRefs } from "pinia"
import { useStoreCanteen } from "@/stores/canteen.js"
import { useStoreTeledeclaration } from "@/stores/teledeclaration.js"
import { useStoreInvitations } from "@/stores/invitations.js"
import AppLinkMailto from "@/components/AppLinkMailto.vue"
import AppLinkRouter from "@/components/AppLinkRouter.vue"
import AppBadgeCanteen from "@/components/AppBadgeCanteen.vue"
import AppBadgeSiretSiren from "@/components/AppBadgeSiretSiren.vue"
import IconLink from "@/components/IconLink.vue"
import GestionnaireTeledeclarationNav from "@/components/GestionnaireTeledeclarationNav.vue"
import AppInvitationCard from "@/components/AppInvitationCard.vue"
import CanteenModalInvitation from "@/components/CanteenModalInvitation.vue"

/* Route */
const route = useRoute()
const currentRoute = computed(() => route.name)

/* Store */
const canteenStore = useStoreCanteen()
const { canteenInformations } = storeToRefs(canteenStore)
const teledeclarationStore = useStoreTeledeclaration()
const { canteenAction } = storeToRefs(teledeclarationStore)
const invitationsStore = useStoreInvitations()

/* Invitations */
const canteenInvitations = computed(() => invitationsStore.getCanteenInvitations(canteenInformations.value?.id))
const invitationSelected = ref(null)
const showInvitationModal = ref(false)

const openInvitationModal = (invitation) => {
  invitationSelected.value = invitation
  showInvitationModal.value = true
}

const updateCanteenGroupe = (invitation) => {
  canteenStore.setValue("groupe", invitation.creationCanteen)
}

/* Reload the teledeclaration data when coming back to the canteen pages */
onBeforeRouteLeave(() => teledeclarationStore.refreshStore())

/* Sidebar links */
const menuItems = computed(() =>  {
  const isGroupe = canteenInformations.value?.isGroupe
  const cantineActive = currentRoute.value === "GestionnaireCantine"
  const gestionnairesActive = currentRoute.value === "GestionnaireCantineGestionnaires"
  const pagePubliqueActive = currentRoute.value === "GestionnaireCantinePagePublique"
  const teledeclarationsActive = currentRoute.value === "GestionnaireCantineTeledeclarations"
  const cantinesGroupeActive = currentRoute.value === "GestionnaireCantineGroupe"

  const cantinePage = {
    text: isGroupe ? "Informations du groupe" : "Informations de la cantine",
    to: { name: "GestionnaireCantine" },
    active: cantineActive
  }
  const gestionnairesPage = {
    text: isGroupe ? "Gestionnaires du groupe" : "Gestionnaires de la cantine",
    to: { name: "GestionnaireCantineGestionnaires" },
    active: gestionnairesActive
  }
  const cantinesGroupePage = {
    text: "Cantines du groupe",
    to: { name: "GestionnaireCantineGroupe" },
    active: cantinesGroupeActive
  }
  const pagePubliquePage = {
    text: "Page publique et affiche",
    to: { name: "GestionnaireCantinePagePublique" },
    active: pagePubliqueActive
  }
  const teledeclarationsPage =  {
    text: "Toutes les télédéclarations",
    to: { name: "GestionnaireCantineTeledeclarations" },
    active: teledeclarationsActive
  }

  // Dynamic links
  const pages = []
  pages.push(cantinePage)
  pages.push(gestionnairesPage)
  if (isGroupe) pages.push(cantinesGroupePage)
  else pages.push(pagePubliquePage)
  pages.push(teledeclarationsPage)

  return pages
})
</script>

<template>
  <div v-if="canteenInformations" class="layout-sidebar-canteen">
    <DsfrAlert title="La page établissement a évolué" type="info" class="fr-mb-4w">
      <p>
        Cette nouvelle version a été construite à partir de vos retours dans un souci de simplicité, de performance et de sécurité. <br/>
      </p>
      <p>
        IMPORTANT : l’environnement propre aux bilans (ex. « Mon bilan annuel ») sera intégré dans une seconde version dans le courant de l’automne. <br/>
        En attendant, retrouvez vos données via les justificatifs de télédéclaration, page <AppLinkRouter :to="{ name: 'GestionnaireCantineTeledeclarations', hash: '#sidebar-canteen-content' }" title="Toutes les télédéclarations" />.
      </p>
      <p>Pour toute remarque ou question : <AppLinkMailto /></p>
    </DsfrAlert>
    <h1>{{ canteenInformations.name }}</h1>
    <div class="ma-cantine--flex-start ma-cantine--flex-gap-1 fr-mb-4w">
      <AppBadgeCanteen :canteen="canteenInformations" />
      <DsfrBadge v-if="canteenInformations.isPetiteStructure" label="Petite structure éligible" type="info" :noIcon="true" />
      <DsfrBadge :label="`ID : ${canteenInformations.id}`" type="neutral" />
      <AppBadgeSiretSiren :canteen="canteenInformations" />
    </div>
    <div v-if="canteenInformations.groupe" class="layout-sidebar-canteen__groupe fr-mb-4w fr-ml-1w fr-mt-n4w">
      <IconLink bottom="50%" class="layout-sidebar-canteen__icon-link" />
      <p class="fr-mb-0 fr-py-1w">Nom du groupe : <span class="fr-text--bold">{{ canteenInformations.groupe.name }}</span></p>
    </div>
    <div v-if="canteenInvitations.length > 0" class="fr-mb-4w">
      <AppInvitationCard
        v-for="invitation in canteenInvitations"
        :key="invitation.id"
        :invitation="invitation"
        @answer="openInvitationModal(invitation)"
        class="fr-mb-1w"
      />
    </div>
    <div class="fr-grid-row ma-cantine--sticky__container">
      <div class="layout-sidebar-canteen__sidebar-container fr-col-12 fr-col-md-3 fr-background-default--grey">
        <div class="ma-cantine--sticky__top">
          <GestionnaireTeledeclarationNav :canteen="canteenInformations" />
          <DsfrSideMenu :menu-items="menuItems" buttonLabel="Voir le menu" titleTag="p" />
        </div>
      </div>
      <section id="sidebar-canteen-content" class="fr-col-12 fr-col-md-9 fr-pb-2w">
        <RouterView />
      </section>
    </div>
    <CanteenModalInvitation
      :opened="showInvitationModal"
      :invitation="invitationSelected"
      :canteen-action="canteenAction"
      @close="showInvitationModal = false"
      @accept="updateCanteenGroupe"
    />
  </div>
</template>

<style lang="scss">
.layout-sidebar-canteen {
  &__groupe {
    display: flex;
    gap: 0.25rem;
  }
  &__icon-link {
    width: 1.25rem
  }
  &__sidebar-container {
    .fr-sidemenu__title {
      display: none !important;
    }
    .fr-sidemenu__inner {
      padding-right: 0 !important;
      box-shadow: none !important;
    }
  }
}
</style>
