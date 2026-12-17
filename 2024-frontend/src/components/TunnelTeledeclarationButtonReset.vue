<script setup>
import { ref } from "vue"
import { useRoute } from "vue-router"
import { useStoreTeledeclaration } from "@/stores/teledeclaration"
import TunnelTeledeclarationModalReset from "@/components/TunnelTeledeclarationModalReset.vue"

const route = useRoute()
const storeTeledeclaration = useStoreTeledeclaration()

/* Modal */
const showModal = ref(false)

/* Reset */
const resetPage = () => {
  storeTeledeclaration.resetPageProgression(route.meta)
  storeTeledeclaration.resetPageFields(route.name)
  showModal.value = false
}
</script>
<template>
  <div class="fr-grid-row fr-grid-row--center fr-my-4w">
    <DsfrButton
      tertiary
      icon="fr-icon-refresh-line"
      label="Réinitialiser mes réponses"
      @click="showModal = true"
    />
  </div>
  <TunnelTeledeclarationModalReset
    :opened="showModal"
    @close="showModal = false"
    @continue="resetPage"
  />
</template>
