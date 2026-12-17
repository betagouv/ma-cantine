<script setup>
import documentation from "@/data/documentation.json"
import tunnelTeledeclarationService from "@/services/tunnelTeledeclaration.js"
import TunnelTeledeclarationField from "@/components/TunnelTeledeclarationField.vue"
import TunnelTeledeclarationGroupTitle from "@/components/TunnelTeledeclarationGroupTitle.vue"

/* Fields */
const commerceEquitableSuffix = "DontCommerceEquitable"
const totalAchatsFields = tunnelTeledeclarationService.getFieldsFromGroup("egalimCompleteTotalFamilles")
const bioFields = tunnelTeledeclarationService.getFieldsFromGroup("egalimCompleteBio")
const bioMainFields = bioFields.filter((field) => !field.endsWith(commerceEquitableSuffix))
const labelRougeFields = tunnelTeledeclarationService.getFieldsFromGroup("egalimCompleteLabelRouge")
const aocaopFields = tunnelTeledeclarationService.getFieldsFromGroup("egalimCompleteAocaop")
const igpFields = tunnelTeledeclarationService.getFieldsFromGroup("egalimCompleteIgp")
const stgFields = tunnelTeledeclarationService.getFieldsFromGroup("egalimCompleteStg")
const hveFields = tunnelTeledeclarationService.getFieldsFromGroup("egalimCompleteHve")
const pecheDurableFields = tunnelTeledeclarationService.getFieldsFromGroup("egalimCompletePecheDurable")
const rupFields = tunnelTeledeclarationService.getFieldsFromGroup("egalimCompleteRup")
const commerceEquitableFields = tunnelTeledeclarationService.getFieldsFromGroup("egalimCompleteCommerceEquitable")
const fermierFields = tunnelTeledeclarationService.getFieldsFromGroup("egalimCompleteFermier")
const externalitesFields = tunnelTeledeclarationService.getFieldsFromGroup("egalimCompleteExternalites")
const performanceFields = tunnelTeledeclarationService.getFieldsFromGroup("egalimCompletePerformance")

/* Logos */
const logosFolder = "/static/images/quality-labels"
const bioImage = `${logosFolder}/egalim-bio.jpg`
const labelRougeImage = `${logosFolder}/label-rouge.png`
const aocaopImage = `${logosFolder}/Logo-AOC-AOP.png`
const igpImage = `${logosFolder}/IGP.png`
const stgImage = `${logosFolder}/STG.png`
const hveImage = `${logosFolder}/hve.png`
const rupImage = `${logosFolder}/rup.png`
const commerceEquitableImage = `${logosFolder}/commerce-equitable.png`
</script>
<template>
  <div class="fr-mb-9w">
    <TunnelTeledeclarationGroupTitle title="Total des achats par famille de produits" />
    <div class="fr-grid-row fr-grid-row--gutters">
      <div v-for="field in totalAchatsFields" :key="field" class="fr-col-12 fr-col-md-6">
        <TunnelTeledeclarationField :name="field" />
      </div>
    </div>
  </div>
  <div class="fr-mb-9w">
    <TunnelTeledeclarationGroupTitle
      title="Achats bio ou avec mention « en conversion vers l’agriculture biologique », par famille de produits"
      :logo="bioImage"
      logo-alt="Label bio"
      :documentation="documentation.commerceEquitable"
    />
    <div class="fr-grid-row fr-grid-row--gutters">
      <div v-for="field in bioMainFields" :key="field" class="fr-col-12 fr-col-md-6">
        <TunnelTeledeclarationField :name="field" />
        <TunnelTeledeclarationField :name="`${field}${commerceEquitableSuffix}`" />
      </div>
    </div>
  </div>
  <div class="fr-mb-9w">
    <TunnelTeledeclarationGroupTitle title="Label rouge, par famille de produits" :logo="labelRougeImage" logo-alt="Label rouge" />
    <div class="fr-grid-row fr-grid-row--gutters">
      <div v-for="field in labelRougeFields" :key="field" class="fr-col-12 fr-col-md-6">
        <TunnelTeledeclarationField :name="field" />
      </div>
    </div>
  </div>
  <div class="fr-mb-9w">
    <TunnelTeledeclarationGroupTitle title="AOC / AOP, par famille de produits" :logo="aocaopImage" logo-alt="Labels AOC et AOP" />
    <div class="fr-grid-row fr-grid-row--gutters">
      <div v-for="field in aocaopFields" :key="field" class="fr-col-12 fr-col-md-6">
        <TunnelTeledeclarationField :name="field" />
      </div>
    </div>
  </div>
  <div class="fr-mb-9w">
    <TunnelTeledeclarationGroupTitle title="IGP, par famille de produits" :logo="igpImage" logo-alt="Label IGP" />
    <div class="fr-grid-row fr-grid-row--gutters">
      <div v-for="field in igpFields" :key="field" class="fr-col-12 fr-col-md-6">
        <TunnelTeledeclarationField :name="field" />
      </div>
    </div>
  </div>
  <div class="fr-mb-9w">
    <TunnelTeledeclarationGroupTitle title="STG, par famille de produits" :logo="stgImage" logo-alt="Label STG" />
    <div class="fr-grid-row fr-grid-row--gutters">
      <div v-for="field in stgFields" :key="field" class="fr-col-12 fr-col-md-6">
        <TunnelTeledeclarationField :name="field" />
      </div>
    </div>
  </div>
  <div class="fr-mb-9w">
    <TunnelTeledeclarationGroupTitle
      title="Certification environnementale de niveau 2 ou 3 (Haute Valeur Environnementale - HVE), par famille de produits"
      badge="Nouveauté loi UPSA"
      :logo="hveImage"
      logo-alt="Label Haute Valeur Environnementale"
      :documentation="documentation.hveCertificationEnvironnementale"
    />
    <div class="fr-grid-row fr-grid-row--gutters">
      <div v-for="field in hveFields" :key="field" class="fr-col-12 fr-col-md-6">
        <TunnelTeledeclarationField :name="field" />
      </div>
    </div>
  </div>
  <div class="fr-mb-9w">
    <TunnelTeledeclarationGroupTitle
      title="Ecolabel pêche durable, 7°bis ou 7°ter"
      badge="Nouveauté loi UPSA"
      :documentation="documentation.pecheDurable"
    />
    <div class="fr-grid-row fr-grid-row--gutters">
      <div v-for="field in pecheDurableFields" :key="field" class="fr-col-12 fr-col-md-6">
        <TunnelTeledeclarationField :name="field" />
      </div>
    </div>
  </div>
  <div class="fr-mb-9w">
    <TunnelTeledeclarationGroupTitle title="RUP, par famille de produits" :logo="rupImage" logo-alt="Logo Région ultrapériphérique" />
    <div class="fr-grid-row fr-grid-row--gutters">
      <div v-for="field in rupFields" :key="field" class="fr-col-12 fr-col-md-6">
        <TunnelTeledeclarationField :name="field" />
      </div>
    </div>
  </div>
  <div class="fr-mb-9w">
    <TunnelTeledeclarationGroupTitle
      title="Commerce équitable non bio, par famille de produits"
      :logo="commerceEquitableImage"
      logo-alt="Label Commerce équitable"
      :documentation="documentation.commerceEquitable"
    />
    <div class="fr-grid-row fr-grid-row--gutters">
      <div v-for="field in commerceEquitableFields" :key="field" class="fr-col-12 fr-col-md-6">
        <TunnelTeledeclarationField :name="field" />
      </div>
    </div>
  </div>
  <div class="fr-mb-9w">
    <TunnelTeledeclarationGroupTitle
      title="Produits « fermiers », 3°quater ou 4°bis, par famille de produits"
      badge="Nouveauté loi UPSA"
      :documentation="documentation.fermier"
    />
    <div class="fr-grid-row fr-grid-row--gutters">
      <div v-for="field in fermierFields" :key="field" class="fr-col-12 fr-col-md-6">
        <TunnelTeledeclarationField :name="field" />
      </div>
    </div>
  </div>
  <div class="fr-mb-9w">
    <TunnelTeledeclarationGroupTitle
      title="Produits sélectionnés sur la base de critères d’externalités environnementales"
      :documentation="documentation.externalites"
    />
    <div class="fr-grid-row fr-grid-row--gutters">
      <div v-for="field in externalitesFields" :key="field" class="fr-col-12 fr-col-md-6">
        <TunnelTeledeclarationField :name="field" />
      </div>
    </div>
  </div>
  <div class="fr-mb-9w">
    <TunnelTeledeclarationGroupTitle
      title="Produits sélectionnés sur la base de critères de performance environnementale et d’approvisionnements directs"
      :documentation="documentation.performance"
    />
    <div class="fr-grid-row fr-grid-row--gutters">
      <div v-for="field in performanceFields" :key="field" class="fr-col-12 fr-col-md-6">
        <TunnelTeledeclarationField :name="field" />
      </div>
    </div>
  </div>
</template>
