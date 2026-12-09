<script setup>
import documentation from "@/data/documentation.json"
import tunnelTeledeclarationService from "@/services/tunnelTeledeclaration.js"
import TunnelTeledeclarationField from "@/components/TunnelTeledeclarationField.vue"
import TunnelTeledeclarationGroupTitle from "@/components/TunnelTeledeclarationGroupTitle.vue"

/* Fields */
const bioFields = tunnelTeledeclarationService.getFieldsFromGroup("egalimSimpleBio")
const siqoFields = tunnelTeledeclarationService.getFieldsFromGroup("egalimSimpleSiqo")
const viandeFamilleFields = tunnelTeledeclarationService.getFieldsFromGroup("egalimSimpleViandes")
const poissonFamilleFields = tunnelTeledeclarationService.getFieldsFromGroup("egalimSimplePoissons")
const autresEgalimFields = tunnelTeledeclarationService.getFieldsFromGroup("egalimSimpleAutres")
const externalitesFields = tunnelTeledeclarationService.getFieldsFromGroup("egalimSimpleExternalites")

/* Liens */
const bioImage = "/static/images/quality-labels/egalim-bio.jpg"
const siqoImage = "/static/images/quality-labels/egalim-siqo.jpg"
const bioDocumentation = `${documentation.qualiteDurabiliteProduits}#3-1-les-produits-issus-de-lagriculture-biologique-bio`
const siqoDocumentation = `${documentation.qualiteDurabiliteProduits}#3-2-a-5-les-produits-sous-signes-didentification-de-la-qualite-et-de-lorigine-siqo-hors-bio`
const autresEgalimDocumentation = `${documentation.qualiteDurabiliteProduits}#3-6-a-10-les-autres-labels-compatibles-egalim`
</script>
<template>
  <div class="fr-mb-9w">
    <TunnelTeledeclarationGroupTitle
      title="Achats bio ou avec mention « en conversion vers l’agriculture biologique »"
      :logo="bioImage"
      logo-alt="Label bio"
      :documentation="bioDocumentation"
    />
    <div class="fr-grid-row fr-grid-row--gutters">
      <div v-for="field in bioFields" :key="field" class="fr-col-12 fr-col-md-6">
        <TunnelTeledeclarationField :name="field" />
      </div>
    </div>
  </div>
  <div class="fr-mb-9w">
    <TunnelTeledeclarationGroupTitle
      title="Achats SIQO (hors bio)"
      :logo="siqoImage"
      logo-alt="Labels SIQO : Label Rouge, AOC, AOP, IGP, STG"
      :documentation="siqoDocumentation"
    />
    <div class="fr-grid-row fr-grid-row--gutters">
      <div v-for="field in siqoFields" :key="field" class="fr-col-12 fr-col-md-6">
        <TunnelTeledeclarationField :name="field" />
      </div>
    </div>
  </div>
  <div class="fr-mb-9w">
    <TunnelTeledeclarationGroupTitle title="Famille de produits « Viandes et volailles fraîches et surgelées »" />
    <div class="fr-grid-row fr-grid-row--gutters">
      <div v-for="field in viandeFamilleFields" :key="field" class="fr-col-12 fr-col-md-6">
        <TunnelTeledeclarationField :name="field" />
      </div>
    </div>
  </div>
  <div class="fr-mb-9w">
    <TunnelTeledeclarationGroupTitle title="Famille de produits « Poissons, produits de la mer et de l'aquaculture frais et surgelés »" />
    <div class="fr-grid-row fr-grid-row--gutters">
      <div v-for="field in poissonFamilleFields" :key="field" class="fr-col-12 fr-col-md-6">
        <TunnelTeledeclarationField :name="field" />
      </div>
    </div>
  </div>
  <div class="fr-mb-9w">
    <TunnelTeledeclarationGroupTitle
      title="Autres achats EGalim"
      badge="Nouveauté loi UPSA"
      :documentation="autresEgalimDocumentation"
    />
    <div class="fr-grid-row fr-grid-row--gutters">
      <div v-for="field in autresEgalimFields" :key="field" class="fr-col-12 fr-col-md-6">
        <TunnelTeledeclarationField :name="field" />
      </div>
    </div>
  </div>
  <div class="fr-mb-9w">
    <TunnelTeledeclarationGroupTitle
      title="Approvisionnements sélectionnés via des critères d'achat"
      :documentation="documentation.criteresSelection"
    />
    <div class="fr-grid-row fr-grid-row--gutters">
      <div v-for="field in externalitesFields" :key="field" class="fr-col-12 fr-col-md-6">
        <TunnelTeledeclarationField :name="field" />
      </div>
    </div>
  </div>
</template>
