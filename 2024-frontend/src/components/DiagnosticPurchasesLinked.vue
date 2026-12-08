<script setup>
import { computed, ref } from "vue"
import { storeToRefs } from "pinia"
import { useStorePurchaseSummary } from "@/stores/purchaseSummary.js"
import { formatNumber } from "@/utils.js"
import documentation from "@/data/documentation.json"
import AppModalIframe from "@/components/AppModalIframe.vue"

/* Store */
const purchaseSummaryStore = useStorePurchaseSummary()
const { purchaseSummary, hasPurchaseTotal } = storeToRefs(purchaseSummaryStore)
const purchaseAmount = computed(() => `${formatNumber(purchaseSummary.value?.valeurTotale)} €`)
const iconLink = "/static/images/logo-osa-bleu.svg"

/* Modal */
const modalTitle = "En savoir plus sur l’Outil Suivi des Achats"
const opened = ref(false)
</script>

<template>
  <div class="diagnostic-purchases-linked fr-background-alt--blue-france fr-p-4w">
    <div class="diagnostic-purchases-linked__top fr-mb-2w">
      <img :src="iconLink" alt="Logo outil Mes achats" class="diagnostic-purchases-linked__icon" />
      <p class="diagnostic-purchases-linked__title fr-text--bold fr-mb-0">Souhaitez-vous pré-remplir votre bilan à partir des données de votre suivi des achats ?</p>
      <DsfrButton label="En savoir +" icon="ri-information-line" secondary class="diagnostic-purchases-linked__button" size="sm" @click="opened = true" />
    </div>
    <p v-if="hasPurchaseTotal" class="fr-mb-1w">
      Vous avez <span class="fr-text--bold">{{ purchaseAmount }}</span> d’achats détectés dans votre suivi des achats.
    </p>
    <p v-else class="fr-mb-1w">
      Vous n’avez pas d’achats détectés dans votre suivi des achats.
    </p>
    <slot />
    <AppModalIframe :opened="opened" :title="modalTitle" :src="documentation.mesAchats" @close="opened = false" />
  </div>
</template>
<style scoped lang="scss">
.diagnostic-purchases-linked {
  &__top {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 2rem;
  }

  &__title {
    flex-shrink: 1;
  }

  &__button {
    flex-shrink: 0;
  }

  &__icon {
    width: 4rem;
    height: 4rem;
  }
}
</style>
