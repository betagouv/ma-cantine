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
  <div class="ma-cantine--flex-end fr-mt-2w">
    <DsfrButton
      secondary
      size="small"
      icon="fr-icon-refresh-line"
      label="Réinitialiser mes réponses"
      @click="resetPage"
    />
  </div>
</template>
