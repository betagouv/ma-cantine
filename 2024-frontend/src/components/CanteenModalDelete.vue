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

const title = computed(() => {
  const name = canteenInformations.value?.name
  return canteenInformations.value?.isGroupe ? `Archiver mon groupe « ${name} »` : `Archiver ma cantine « ${name} »`
})

const deleteCanteen = () => {
  const { name, isGroupe } = canteenInformations.value
  loading.value = true
  canteenService
    .deleteCanteen(canteenInformations.value.id)
    .then((response) => {
      if (response.status === "error") displayError(response)
      else displaySuccess(name, isGroupe)
    })
    .catch(displayError)
}

const displaySuccess = (name, isGroupe) => {
  const archived = isGroupe ? `Le groupe « ${name} » a bien été archivé` : `La cantine « ${name} » a bien été archivée`
  rootStore.notify({
    message: `${archived}, s'il s'agit d'une erreur vous pouvez nous contacter à l'adresse ${window.CONTACT_EMAIL}.`,
    status: "success",
    title: isGroupe ? "Groupe archivé" : "Cantine archivée",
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
    :title="title"
    @close="emit('close')"
  >
    <p>En archivant l'établissement :</p>
    <ul class="fr-mb-4w">
      <li>il sera automatiquement masqué de votre tableau de bord</li>
      <li>il sera retiré du registre national des cantines</li>
      <li>il sera retiré de l’annuaire des cantines</li>
      <li>tous les bilans déjà déclarés seront conservés</li>
    </ul>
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
