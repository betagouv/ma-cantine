<script setup>
import { ref } from "vue"
import documentation from "@/data/documentation.json"
import AppModalIframe from "@/components/AppModalIframe.vue"

const iconLink = "/static/images/logo-osa-bleu.svg"
const modalTitle = "En savoir plus sur l’Outil Suivi des Achats"
const opened = ref(false)
</script>

<template>
  <div class="ma-cantine--flex-between ma-cantine--flex-gap-2 fr-background-alt--grey fr-p-3w">
    <img :src="iconLink" alt="Logo outil Mes achats" class="ma-cantine--width-2w" />
    <p class="fr-text--bold fr-mb-0">
      <slot />
    </p>
    <DsfrButton label="En savoir +" icon="ri-information-line" secondary size="sm" class="ma-cantine--flex-shrink-0" @click="opened = true" />
  </div>
  <AppModalIframe :opened="opened" :title="modalTitle" :src="documentation.mesAchats" @close="opened = false" />
</template>
