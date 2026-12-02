<script setup>
import { ref } from "vue"
import { useRootStore } from "@/stores/root.js"
import { useStoreTeledeclaration } from "@/stores/teledeclaration.js"

defineProps(["opened"])
const emit = defineEmits(["close"])

const rootStore = useRootStore()
const teledeclarationStore = useStoreTeledeclaration()
const loading = ref(false)

const cancelTeledeclaration = () => {
  loading.value = true
  teledeclarationStore
    .cancelTeledeclaration()
    .then((response) => {
      if (response?.status === "error" || response instanceof Error) rootStore.notifyServerError(response)
      else {
        rootStore.notify({ status: "success", title: "Télédéclaration annulée" })
        emit("close")
      }
    })
    .catch((e) => rootStore.notifyServerError(e))
    .finally(() => {
      loading.value = false
    })
}
</script>

<template>
  <DsfrModal
    :opened="opened"
    title="Annuler ma télédéclaration"
    @close="emit('close')"
  >
    <p>
      En annulant votre télédéclaration l'ensemble des données restent saisies mais votre télédéclaration passera en statut
      <DsfrBadge label="À télédéclarer" type="warning" no-icon small />.
    </p>
    <p class="fr-text--bold">Confirmez-vous l’annulation de votre télédéclaration ?</p>
    <div class="ma-cantine--flex-end">
      <DsfrButton
        secondary
        label="Non"
        :disabled="loading"
        @click="emit('close')"
      />
      <DsfrButton
        primary
        label="Oui, je confirme"
        :disabled="loading"
        @click="cancelTeledeclaration"
      />
    </div>
  </DsfrModal>
</template>
