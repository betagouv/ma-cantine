<script setup>
import { computed } from 'vue'
import { storeToRefs } from 'pinia'
import { useRouter } from 'vue-router'
import { useStoreCanteen } from '@/stores/canteen'
import AppLinkRouter from '@/components/AppLinkRouter.vue'
import CanteenCardPublicPage from '@/components/CanteenCardPublicPage.vue'

/* Router */
const router = useRouter()

/* Stores */
const canteenStore = useStoreCanteen()
const { canteenInformations } = storeToRefs(canteenStore)
const isGroupe = computed(() => canteenInformations.value.isGroupe)
const title = computed(() => isGroupe.value ? 'Complétez les volets thématiques' : 'Complétez les volets thématiques et votre page publique')

/* Redirects */
const topButtons = computed(() => {
  return [
    {
      label: 'Quitter la télédéclaration',
      icon: 'ri-close-line',
      tertiary: true,
      onclick: () => {
        router.push({ name: 'GestionnaireCantineTeledeclarationEnCours' })
      },
    },
    {
      label: 'Compléter les volets thématiques',
      icon: 'ri-arrow-right-line',
      iconRight: true,
      onclick: () => {
        router.push({ name: 'GestionnaireTunnelConvives' })
      },
    }
  ]
})

</script>
<template>
  <DsfrButtonGroup :buttons="topButtons" inlineLayoutWhen="always" align="right" class="fr-mb-2w" />
  <DsfrAlert
    title="Votre télédéclaration a été prise en compte"
    icon="ri-checkbox-circle-fill"
    type="success"
    class="fr-mb-4w"
  >
    <p>
      Vous retrouverez votre justificatif de télédéclaration et la synthèse de votre positionnement par rapport aux obligations de la loi dans la <AppLinkRouter :title="`page de votre ${isGroupe ? 'groupe' : 'cantine'}`" :to="{ name: 'GestionnaireCantineTeledeclarationEnCours' }" />.
    </p>
  </DsfrAlert>
  <h2 class="fr-h5">{{ title }}</h2>
  <p class="ma-cantine--bold">Envie de faire rayonner vos engagements pour une restauration collective durable et de qualité ?</p>
  <p>
    Renseignez vos avancées sur <span class="ma-cantine--bold">l’information des convives</span>, la <span class="ma-cantine--bold">lutte contre le gaspillage alimentaire</span>, la <span class="ma-cantine--bold">diversification des sources de protéines</span> et <span class="ma-cantine--bold">menus végétariens</span> et la <span class="ma-cantine--bold">substitution des plastiques</span>, pour :
  </p>
  <ul class="fr-mb-4w">
    <li v-if="!isGroupe">
      <span class="ma-cantine--bold">Rendre visible votre prise en compte des objectifs de la loi EGalim</span> via votre page publique (accessible via le moteur de recherche “Trouver une cantine”)
    </li>
    <li>
      <span class="ma-cantine--bold">Contribuer de manière anonyme à l’Observatoire EGalim</span> en restauration collective et au bilan statistique annuel, transmis chaque année au Parlement.
    </li>
  </ul>
  <CanteenCardPublicPage :canteen="canteenInformations" class="fr-mb-4w" />
</template>
