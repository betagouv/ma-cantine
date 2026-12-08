<script setup>
import documentation from "@/data/documentation.json"
import TunnelTeledeclarationField from "@/components/TunnelTeledeclarationField.vue"
import TunnelTeledeclarationGroupTitle from "@/components/TunnelTeledeclarationGroupTitle.vue"

const totalAchatsFields = [
  "valeurViandesVolailles",
  "valeurProduitsDeLaMer",
  "valeurCharcuterie",
  "valeurFruitsEtLegumes",
  "valeurProduitsLaitiers",
  "valeurBoulangerie",
  "valeurAutres",
  "valeurBoissons",
]
const bioFields = [
  ["valeurViandesVolaillesBio", "valeurViandesVolaillesBioDontCommerceEquitable"],
  ["valeurProduitsDeLaMerBio", "valeurProduitsDeLaMerBioDontCommerceEquitable"],
  ["valeurCharcuterieBio", "valeurCharcuterieBioDontCommerceEquitable"],
  ["valeurFruitsEtLegumesBio", "valeurFruitsEtLegumesBioDontCommerceEquitable"],
  ["valeurProduitsLaitiersBio", "valeurProduitsLaitiersBioDontCommerceEquitable"],
  ["valeurBoulangerieBio", "valeurBoulangerieBioDontCommerceEquitable"],
  ["valeurAutresBio", "valeurAutresBioDontCommerceEquitable"],
  ["valeurBoissonsBio", "valeurBoissonsBioDontCommerceEquitable"],
]
const labelRougeFields = [
  "valeurViandesVolaillesLabelRouge",
  "valeurProduitsDeLaMerLabelRouge",
  "valeurCharcuterieLabelRouge",
  "valeurFruitsEtLegumesLabelRouge",
  "valeurProduitsLaitiersLabelRouge",
  "valeurBoulangerieLabelRouge",
  "valeurAutresLabelRouge",
]
const aocaopFields = [
  "valeurViandesVolaillesAocaop",
  "valeurProduitsDeLaMerAocaop",
  "valeurCharcuterieAocaop",
  "valeurFruitsEtLegumesAocaop",
  "valeurProduitsLaitiersAocaop",
  "valeurBoulangerieAocaop",
  "valeurAutresAocaop",
  "valeurBoissonsAocaop",
]
const igpFields = [
  "valeurViandesVolaillesIgp",
  "valeurProduitsDeLaMerIgp",
  "valeurCharcuterieIgp",
  "valeurFruitsEtLegumesIgp",
  "valeurProduitsLaitiersIgp",
  "valeurBoulangerieIgp",
  "valeurAutresIgp",
  "valeurBoissonsIgp",
]
const stgFields = [
  "valeurViandesVolaillesStg",
  "valeurProduitsDeLaMerStg",
  "valeurCharcuterieStg",
  "valeurFruitsEtLegumesStg",
  "valeurProduitsLaitiersStg",
  "valeurBoulangerieStg",
  "valeurAutresStg",
  "valeurBoissonsStg",
]
const hveFields = [
  "valeurViandesVolaillesHve",
  "valeurProduitsDeLaMerHve",
  "valeurCharcuterieHve",
  "valeurFruitsEtLegumesHve",
  "valeurProduitsLaitiersHve",
  "valeurBoulangerieHve",
  "valeurAutresHve",
  "valeurBoissonsHve",
]
const pecheDurableFields = ["valeurProduitsDeLaMerPecheDurable"]
const rupFields = [
  "valeurViandesVolaillesRup",
  "valeurProduitsDeLaMerRup",
  "valeurCharcuterieRup",
  "valeurFruitsEtLegumesRup",
  "valeurProduitsLaitiersRup",
  "valeurBoulangerieRup",
  "valeurAutresRup",
  "valeurBoissonsRup",
]
const commerceEquitableFields = [
  "valeurViandesVolaillesCommerceEquitable",
  "valeurProduitsDeLaMerCommerceEquitable",
  "valeurCharcuterieCommerceEquitable",
  "valeurFruitsEtLegumesCommerceEquitable",
  "valeurProduitsLaitiersCommerceEquitable",
  "valeurBoulangerieCommerceEquitable",
  "valeurAutresCommerceEquitable",
  "valeurBoissonsCommerceEquitable",
]
const fermierFields = [
  "valeurViandesVolaillesFermier",
  "valeurProduitsDeLaMerFermier",
  "valeurCharcuterieFermier",
  "valeurFruitsEtLegumesFermier",
  "valeurProduitsLaitiersFermier",
  "valeurBoulangerieFermier",
  "valeurAutresFermier",
  "valeurBoissonsFermier",
]
const externalitesFields = [
  "valeurViandesVolaillesExternalites",
  "valeurProduitsDeLaMerExternalites",
  "valeurCharcuterieExternalites",
  "valeurFruitsEtLegumesExternalites",
  "valeurProduitsLaitiersExternalites",
  "valeurBoulangerieExternalites",
  "valeurAutresExternalites",
  "valeurBoissonsExternalites",
]
const performanceFields = [
  "valeurViandesVolaillesPerformance",
  "valeurProduitsDeLaMerPerformance",
  "valeurCharcuteriePerformance",
  "valeurFruitsEtLegumesPerformance",
  "valeurProduitsLaitiersPerformance",
  "valeurBoulangeriePerformance",
  "valeurAutresPerformance",
  "valeurBoissonsPerformance",
]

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
      <div v-for="group in bioFields" :key="group[0]" class="fr-col-12 fr-col-md-6">
        <TunnelTeledeclarationField v-for="field in group" :key="field" :name="field" />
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
