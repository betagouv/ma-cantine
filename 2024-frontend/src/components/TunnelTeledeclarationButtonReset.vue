<script setup>
import { useRoute } from "vue-router"
import { useStoreTeledeclaration } from "@/stores/teledeclaration"

const route = useRoute()
const storeTeledeclaration = useStoreTeledeclaration()
const resetPage = () => {
  storeTeledeclaration.resetPageProgression(route.meta)
  storeTeledeclaration.resetPage(route.name)
}
</script>
<template>
  <div class="fr-grid-row fr-grid-row--center fr-my-4w">
    <DsfrButton
      tertiary
      icon="fr-icon-refresh-line"
      label="Réinitialiser mes réponses"
      @click="resetPage"
    />
  </div>
</template>
