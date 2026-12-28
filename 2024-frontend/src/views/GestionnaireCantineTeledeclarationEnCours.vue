<script setup>
import { computed, ref } from "vue"
import { storeToRefs } from "pinia"
import { useRouter } from "vue-router"
import { useStoreCanteen } from "@/stores/canteen.js"
import { useStoreTeledeclaration } from "@/stores/teledeclaration.js"
import { useRootStore } from "@/stores/root.js"
import diagnosticService from "@/services/diagnostics.js"
import diagnosticsMacaron from "@/services/diagnosticsMacaron.js"
import urlService from "@/services/urls.js"
import documentation from "@/data/documentation.json"
import { formatNumber } from "@/utils.js"
import GestionnaireSidebarTitle from "@/components/GestionnaireSidebarTitle.vue"
import AppDropdownMenu from "@/components/AppDropdownMenu.vue"
import AppHelpCard from "@/components/AppHelpCard.vue"
import AppLinkRouter from "@/components/AppLinkRouter.vue"
import DiagnosticSatellitesLinked from "@/components/DiagnosticSatellitesLinked.vue"
import DiagnosticPurchasesLinked from "@/components/DiagnosticPurchasesLinked.vue"
import DiagnosticApprovisionnementsAdditionnels from "@/components/DiagnosticApprovisionnementsAdditionnels.vue"
import DiagnosticSummaryAccordions from "@/components/DiagnosticSummaryAccordions.vue"
import DiagnosticPdf from "@/components/DiagnosticPdf.vue"
import DiagnosticModalCancel from "@/components/DiagnosticModalCancel.vue"
import DiagnosticModalEditApprovisionnements from "@/components/DiagnosticModalEditApprovisionnements.vue"
import AppDeleteCard from "@/components/AppDeleteCard.vue"
import CanteenCardPublicPage from "@/components/CanteenCardPublicPage.vue"
import IconMacaronApprovisionnement from "@/components/IconMacaronApprovisionnement.vue"
import IconMacaronInformation from "@/components/IconMacaronInformation.vue"
import IconMacaronGaspillage from "@/components/IconMacaronGaspillage.vue"
import IconMacaronDiversification from "@/components/IconMacaronDiversification.vue"
import IconMacaronPlastique from "@/components/IconMacaronPlastique.vue"

const rootStore = useRootStore()
const canteenStore = useStoreCanteen()
const router = useRouter()
const currentYear = new Date().getFullYear()
const { canteenInformations } = storeToRefs(canteenStore)
const isConceded = computed(() => canteenInformations.value.managementType === "conceded")
const isInGroupe = computed(() => !!canteenInformations.value.groupe)
const publicPageLink = computed(() => ({ name: "CanteenPage", params: { canteenUrlComponent: urlService.getCanteenUrl(canteenInformations.value) } }))

/* Teledeclaration */
const teledeclarationStore = useStoreTeledeclaration()
const { diagnosticRecap, hasDiagnostic, isTeledeclared } = storeToRefs(teledeclarationStore)
const year = teledeclarationStore.getYear()
const groupeMealCount = computed(() => diagnosticRecap.value?.groupeDiagnosticNombreRepasAn ?? null)

/* Content */
const pageTitle = computed(() => canteenInformations.value.isGroupe ? `Télédéclaration ${currentYear}` : `Ma télédéclaration ${currentYear}`)
const buttonTop = computed(() => {
  switch (true) {
    case isTeledeclared.value:
      return null
    case hasDiagnostic.value:
      return { label: 'Reprendre ma télédéclaration', icon: 'ri-send-plane-line', pageName: "GestionnaireTunnelApproInformations" }
    default:
      return { label: 'Commencer ma télédéclaration', icon: 'ri-send-plane-line' }
  }
})

/* Navigation */
const onClickButtonTop = () => openTunnel(buttonTop.value.pageName)

const openTunnel = (pageName) => {
  if (!pageName) createDiagnostic({ year, diagnosticType: "SIMPLE" }, "GestionnaireTunnelApproInformations")
  else goToTunnel(pageName)
}

const createDiagnostic = (payload, pageName) => {
  diagnosticService.createDiagnostic(canteenInformations.value.id, payload)
    .then((response) => {
      if(response.status === "error") showError(response.message)
      else {
        teledeclarationStore.setDiagnostic(response)
        goToTunnel(pageName)
      }
    })
    .catch((error) => showError(error.message))
}
const goToTunnel = (pageName) => router.push({ name: pageName })
const showError = (message) => rootStore.notifyServerError(message)

/* Volets */
const volets = computed(() => {
  const macaronVolets = diagnosticsMacaron.getMacaronVolets(isTeledeclared.value, diagnosticRecap.value)
  return [
    {
      key: "approvisionnement",
      isAppro: true,
      title: "Approvisionnements",
      macaron: IconMacaronApprovisionnement,
      hasMacaron: macaronVolets.approvisionnement,
      hasErrors: teledeclarationStore.hasVoletErrors("approvisionnement"),
      isFilled: teledeclarationStore.isVoletFilled("approvisionnement"),
      page: { name: "GestionnaireTunnelApproRecapitulatif" }
    },
    {
      key: "information",
      title: "Information des convives",
      macaron: IconMacaronInformation,
      hasMacaron: macaronVolets.information,
      hasErrors: teledeclarationStore.hasVoletErrors("information"),
      isFilled: teledeclarationStore.isVoletFilled("information"),
      page: { name: "GestionnaireTunnelConvives" }
    },
    {
      key: "gaspillage",
      title: "Lutte contre le gaspillage alimentaire",
      macaron: IconMacaronGaspillage,
      hasMacaron: macaronVolets.gaspillage,
      hasErrors: teledeclarationStore.hasVoletErrors("gaspillage"),
      isFilled: teledeclarationStore.isVoletFilled("gaspillage"),
      page: { name: "GestionnaireTunnelGaspillage" }
    },
    {
      key: "diversification",
      title: "Diversification des sources de protéines et menus végétariens",
      macaron: IconMacaronDiversification,
      hasMacaron: macaronVolets.diversification,
      hasErrors: teledeclarationStore.hasVoletErrors("diversification"),
      isFilled: teledeclarationStore.isVoletFilled("diversification"),
      page: { name: "GestionnaireTunnelVegetarien" }
    },
    {
      key: "plastique",
      title: "Substitution du plastique",
      macaron: IconMacaronPlastique,
      hasMacaron: macaronVolets.plastique,
      hasErrors: teledeclarationStore.hasVoletErrors("plastique"),
      isFilled: teledeclarationStore.isVoletFilled("plastique"),
      page: { name: "GestionnaireTunnelPlastique" }
    }
  ]
})

/* Edit */
const showEditApproModal = ref(false)
const editLinks = [
  { label: "Modifier mes approvisionnements", emitEvent: "editAppro" },
  { label: "Modifier mes volets thématiques", to: { name: "GestionnaireTunnelConvives" } },
]

/* Canteens in a groupe */
const navCanteenWithGroup = [
  { label: "Approvisionnements additionnels", emitEvent: "GestionnaireTunnelApproCouvertsAdditionnels" },
  { label: "Volets thématiques", emitEvent: "GestionnaireTunnelConvives" },
]
const openTunnelCanteenWithGroup = (pageName) => {
  if (hasDiagnostic.value) goToTunnel(pageName)
  else createDiagnostic({ year, diagnosticType: "COMPLETE" }, pageName)
}

/* Cancel teledeclaration */
const showCancelModal = ref(false)
</script>
<template>
  <DsfrAlert class="fr-mb-4w" title="Nouvelle télédéclaration en cours de développement" description="Dans le cadre d'amélioration de la télédéclaration 2027, cette page est en cours de développement et n'est pas encore complète ou stabilisée. Vous pouvez toutefois déjà commencer à l'utiliser mais il est possible que vous rencontriez des bugs ou des fonctionnalités non disponibles." type="warning" />
  <GestionnaireSidebarTitle :title="pageTitle">
    <AppDropdownMenu
      v-if="isInGroupe"
      label="Compléter ma télédéclaration"
      icon="fr-icon-edit-line"
      :links="navCanteenWithGroup"
      @click="openTunnelCanteenWithGroup"
    />
    <DsfrButton
      v-else-if="buttonTop"
      primary
      @click="onClickButtonTop"
      :label="buttonTop.label"
      :icon="buttonTop.icon"
    />
    <AppDropdownMenu
      v-else-if="isTeledeclared"
      label="Modifier ma télédéclaration"
      icon="fr-icon-edit-line"
      :links="editLinks"
      @click="showEditApproModal = true"
    />
  </GestionnaireSidebarTitle>
  <DsfrAlert v-if="isInGroupe" type="info" small class="fr-mb-4w">
    <p v-if="groupeMealCount === null">
      <span class="fr-text--bold">Votre groupe n'a pas encore télédéclaré les approvisionnements pour le compte de votre cantine.</span>
      Il a jusqu'à la clôture de la campagne pour le faire. N'hésitez pas à prendre contact avec le gestionnaire du groupe pour anticiper l'organisation de la télédéclaration.
    </p>
    <p v-else>
      <span class="fr-text--bold">Votre groupe a télédéclaré les approvisionnements pour le compte de votre cantine, sur la base de {{ formatNumber(groupeMealCount) }} couverts annuels.</span>
      Si ce nombre ne vous paraît pas cohérent, contactez le gestionnaire de votre groupe.
    </p>
  </DsfrAlert>

  <div class="fr-mb-5w fr-grid-row fr-grid-row--gutters fr-grid-row--top">
    <div v-if="isTeledeclared" class="fr-col-12 fr-col-md-7">
      <h3 class="fr-h5 fr-mb-4w">Valorisez et partagez vos résultats.</h3>
      <p>
        Retrouvez et partagez vos résultats sur <AppLinkRouter title="votre page publique" :to="publicPageLink" /> pour valoriser vos initiatives auprès de votre collectivité, de vos convives et de l'ensemble des acteurs de votre territoire.
      </p>
    </div>
    <div v-else class="fr-col-12 fr-col-md-7">
      <h3 class="fr-h5 fr-mb-4w">Complétez votre bilan EGalim de l’année dernière.</h3>
      <p v-if="canteenInformations.isGroupe">
        Vous allez télédéclarer de manière mutualisée au sein d’une même entité de gestion. Les montants d’achats seront répartis automatiquement au prorata du nombre de couverts annuels de chaque cantine du groupe.
        <strong>Les gestionnaires des cantines n’auront pas accès aux montants d’achats, mais uniquement aux résultats (en %).</strong>
      </p>
      <p v-else-if="isInGroupe">
        En complément de la télédéclaration réalisée par votre groupe, vous pouvez renseigner des données propres à votre cantine.
      </p>
      <div v-else>
        <p>
          Pour télédéclarer, vous devez compléter votre bilan des approvisionnements (volet obligatoire) et, si vous le souhaitez, renseigner vos autres actions en matière de gaspillage, menus végétariens, substitution des plastiques et informations des convives (volets optionnels).
        </p>
        <p>
          Une fois ces informations remplies, pensez bien à valider vos bilans pour finaliser votre télédéclaration.
        </p>
      </div>
    </div>
    <div class="fr-col-12 fr-col-md-5">
      <AppHelpCard v-if="isTeledeclared && diagnosticRecap" title="Les documents essentiels" icon="fr-icon-information-fill">
        <DiagnosticPdf :diagnostic="diagnosticRecap" :canteen-id="canteenInformations.id" />
      </AppHelpCard>
      <AppHelpCard v-else-if="!isTeledeclared" title="Documents utiles pour vous aider à faire votre télédéclaration">
        <ul class="ma-cantine--unstyled-list fr-mb-0">
          <li class="fr-mb-1w">
            <a :href="documentation.teledeclarationMatrice" target="_blank">La matrice de télédéclaration</a>
          </li>
          <li class="fr-mb-1w">
            <a :href="documentation.teledeclarationAntiseche" target="_blank">L’antisèche</a>
          </li>
          <li class="fr-mb-1w">
            <a :href="documentation.teledeclarationKit" target="_blank">Kit du télédéclarant</a>
          </li>
          <li v-if="isConceded" class="fr-mb-1w">
            <a :href="documentation.gestionConcedee" target="_blank">Gestion concédée : bien m’organiser</a>
          </li>
        </ul>
      </AppHelpCard>
    </div>
  </div>
  <DiagnosticApprovisionnementsAdditionnels
    v-if="isInGroupe"
    class="fr-mb-5w"
    @click="openTunnelCanteenWithGroup('GestionnaireTunnelApproCouvertsAdditionnels')"
  />
  <div v-if="hasDiagnostic" class="fr-mb-5w">
    <h3 class="fr-h5 fr-mb-4w">Mon bilan EGalim</h3>
    <DiagnosticSummaryAccordions
      :volets="volets"
      :is-teledeclared="isTeledeclared"
      :diagnostic-recap="diagnosticRecap"
    />
  </div>
  <div v-else-if="!isInGroupe">
    <h3 class="fr-h5 fr-mb-4w">Avant de débuter :</h3>
    <DiagnosticSatellitesLinked class="fr-mt-4w" :canteen-informations="canteenInformations" />
    <DiagnosticPurchasesLinked class="fr-mt-4w">
      <p>
        Si vous utilisez l’Outil de Suivi des Achats, pour pré-remplir votre télédéclaration, assurez-vous d’avoir complété l’ensemble de vos achats de l’année précédente.
      </p>
      <DsfrButton label="Aller sur l'Outil Suivi des Achats" @click="router.push({ name: 'PurchasesHome' })" secondary />
    </DiagnosticPurchasesLinked>
  </div>
  <CanteenCardPublicPage v-if="isTeledeclared" :canteen="canteenInformations" class="fr-mb-5w" />
  <AppDeleteCard
    v-if="isTeledeclared"
    id="annuler-teledeclaration"
    title="Annuler la télédéclaration"
    button-label="Annuler ma télédéclaration"
    @click="showCancelModal = true"
  >
    <p class="fr-mb-0">
      En annulant votre télédéclaration, vos données resteront saisies<span v-if="!canteenInformations.isGroupe"> et toujours visibles sur la page trouver une cantine votre page publique</span>.
    </p>
  </AppDeleteCard>
  <DiagnosticModalEditApprovisionnements :opened="showEditApproModal" @close="showEditApproModal = false" />
  <DiagnosticModalCancel :opened="showCancelModal" @close="showCancelModal = false" />
</template>
