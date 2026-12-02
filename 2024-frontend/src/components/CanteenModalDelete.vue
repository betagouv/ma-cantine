<script setup>
import { ref, computed } from "vue"
import { storeToRefs } from "pinia"
import { useRouter } from "vue-router"
import { useRootStore } from "@/stores/root.js"
import { useStoreCanteen } from "@/stores/canteen.js"
import canteenService from "@/services/canteens.js"

defineProps(["opened"])
const emit = defineEmits(["close"])
const router = useRouter()
const rootStore = useRootStore()
const { canteenInformations } = storeToRefs(useStoreCanteen())
const loading = ref(false)

/* Content */
const sentences = computed(() => {
  const name = canteenInformations.value?.name
  const isGroupe = canteenInformations.value?.isGroupe
  return {
    title: isGroupe ? `Archiver mon groupe « ${name} »` : `Archiver ma cantine « ${name} »`,
    successTitle: isGroupe ? "Groupe archivé" : "Cantine archivée",
    successMessage: isGroupe ? `Le groupe « ${name} » a bien été archivé` : `La cantine « ${name} » a bien été archivée`,
  }
})

/* Action */
const deleteCanteen = () => {
  loading.value = true
  canteenService
    .deleteCanteen(canteenInformations.value.id)
    .then((response) => {
      if (response.status === "error") displayError(response)
      else displaySuccess()
    })
    .catch(displayError)
}

const displaySuccess = () => {
  rootStore.notify({
    message: `${sentences.value.successMessage}, s'il s'agit d'une erreur vous pouvez nous contacter à l'adresse ${window.CONTACT_EMAIL}.`,
    status: "success",
    title: sentences.value.successTitle,
  })
  router.push({ name: "GestionnaireTableauDeBord" })
}

const displayError = (error) => {
  rootStore.notifyServerError(error)
  loading.value = false
}
</script>

<template>
  <DsfrModal
    :opened="opened"
    :title="sentences.title"
    icon="fr-icon-archive-fill"
    @close="emit('close')"
  >
    <p class="fr-mb-1w">En archivant l'établissement :</p>
    <ul class="fr-mb-4w">
      <li>il sera automatiquement masqué de votre tableau de bord</li>
      <li>il sera retiré du registre national des cantines</li>
      <li>il sera retiré de l’annuaire des cantines</li>
      <li>tous les bilans déjà télédéclarés seront conservés</li>
    </ul>
    <p class="fr-text--bold">Souhaitez-vous archiver votre {{ canteenInformations.isGroupe ? "groupe" : "cantine" }} ?</p>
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
        @click="deleteCanteen"
      />
    </div>
  </DsfrModal>
</template>
