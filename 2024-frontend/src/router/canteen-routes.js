/* Components */
import GestionnaireCantine from "@/views/GestionnaireCantine.vue"
import GestionnaireCantineGroupe from "@/views/GestionnaireCantineGroupe.vue"
import GestionnaireCantineTeledeclarationEnCours from "@/views/GestionnaireCantineTeledeclarationEnCours.vue"
import GestionnaireCantineTeledeclarations from "@/views/GestionnaireCantineTeledeclarations.vue"
import GestionnaireCantineGestionnaires from "@/views/GestionnaireCantineGestionnaires.vue"
import GestionnaireCantinePagePublique from "@/views/GestionnaireCantinePagePublique.vue"
import LayoutSidebarCanteen from "@/layouts/LayoutSidebarCanteen.vue"
import campaignService from "@/services/campaigns.js"

/* Route */
const currentYear = window.TELEDECLARATION_YEAR
const canteenRoutes = {
  path: "",
  component: LayoutSidebarCanteen,
  meta: {
    storesRequired: ["canteen", "purchaseSummary", "teledeclaration", "campaignDates", "invitations"],
  },
  children: [
    {
      path: "",
      name: "GestionnaireCantine",
      component: GestionnaireCantine,
      meta: {
        title: "Informations",
        breadcrumbs: [{ to: { name: "GestionnaireTableauDeBord" }, title: "Mon tableau de bord" }],
      },
    },
    {
      path: "cantines-groupe",
      name: "GestionnaireCantineGroupe",
      component: GestionnaireCantineGroupe,
      props: (route) => ({ tab: route.query.tab }),
      meta: {
        title: "Cantines du groupe",
        breadcrumbs: [
          { to: { name: "GestionnaireTableauDeBord" }, title: "Mon tableau de bord" },
          { to: { name: "GestionnaireCantine" }, useCanteenName: true },
        ],
      },
    },
    {
      path: "teledeclaration",
      name: "GestionnaireCantineTeledeclarationEnCours",
      component: GestionnaireCantineTeledeclarationEnCours,
      meta: {
        title: `Ma télédéclaration ${currentYear}`,
        breadcrumbs: [
          { to: { name: "GestionnaireTableauDeBord" }, title: "Mon tableau de bord" },
          { to: { name: "GestionnaireCantine" }, useCanteenName: true },
        ],
      },
      beforeEnter: async (to) => {
        const currentCampaign = await campaignService.getCampaignDates(currentYear)
        if (currentCampaign.inTeledeclaration || currentCampaign.inCorrection) return true
        return { name: "GestionnaireCantineTeledeclarations", params: to.params }
      },
    },
    {
      path: "toutes-teledeclarations",
      name: "GestionnaireCantineTeledeclarations",
      component: GestionnaireCantineTeledeclarations,
      meta: {
        title: "Toutes les télédéclarations",
        breadcrumbs: [
          { to: { name: "GestionnaireTableauDeBord" }, title: "Mon tableau de bord" },
          { to: { name: "GestionnaireCantine" }, useCanteenName: true },
        ],
      },
    },
    {
      path: "gestionnaires",
      name: "GestionnaireCantineGestionnaires",
      component: GestionnaireCantineGestionnaires,
      meta: {
        title: "Gestionnaires",
        breadcrumbs: [
          { to: { name: "GestionnaireTableauDeBord" }, title: "Mon tableau de bord" },
          { to: { name: "GestionnaireCantine" }, useCanteenName: true },
        ],
      },
    },
    {
      path: "page-publique",
      name: "GestionnaireCantinePagePublique",
      component: GestionnaireCantinePagePublique,
      meta: {
        title: "Page publique et affiche à imprimer",
        breadcrumbs: [
          { to: { name: "GestionnaireTableauDeBord" }, title: "Mon tableau de bord" },
          { to: { name: "GestionnaireCantine" }, useCanteenName: true },
        ],
      },
    },
  ],
}

export default canteenRoutes
