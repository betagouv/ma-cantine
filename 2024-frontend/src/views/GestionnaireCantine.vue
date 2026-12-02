<script setup>
import { useRouter } from "vue-router"
import { computed, ref } from "vue"
import { storeToRefs } from "pinia"
import { useStoreCanteen } from "@/stores/canteen.js"
import AppDeleteCard from "@/components/AppDeleteCard.vue"
import CanteenModalDelete from "@/components/CanteenModalDelete.vue"
import GestionnaireSidebarTitle from "@/components/GestionnaireSidebarTitle.vue"
import CanteenDisplayInformations from "@/components/CanteenDisplayInformations.vue"

const router = useRouter()
const { canteenInformations } = storeToRefs(useStoreCanteen())
const title = computed(() => canteenInformations.value?.isGroupe ? 'Informations du groupe' : 'Informations de la cantine')
const editButtonLabel = computed(() => canteenInformations.value?.isGroupe ? 'Modifier les informations du groupe' : 'Modifier les informations de la cantine')

const goToEdit = () => {
  const pageName = canteenInformations.value.isGroupe ? "GestionnaireCantineGroupeModifier" : "GestionnaireCantineRestaurantModifier"
  router.push({ name: pageName })
}

/* Archive */
const archiveLabel = computed(() => canteenInformations.value?.isGroupe ? "Archiver ce groupe" : "Archiver cette cantine")
const showDeleteModal = ref(false)
</script>

<template>
  <GestionnaireSidebarTitle :title="title">
    <DsfrButton
      @click="goToEdit"
      :label="editButtonLabel"
      icon="ri-pencil-line"
    />
  </GestionnaireSidebarTitle>
  <CanteenDisplayInformations
    :canteen-is-groupe="canteenInformations.isGroupe"
    :canteen-information="canteenInformations"
  />
  <AppDeleteCard
    class="fr-mt-6w"
    icon="mdi mdi-archive"
    :title="archiveLabel"
    :button-label="archiveLabel"
    @click="showDeleteModal = true"
  >
    <p class="fr-mb-0">
      <span v-if="canteenInformations.isGroupe">La gestion groupée des cantines du groupe n’est plus pertinente ?</span>
      <span v-else>Vous ne souhaitez plus faire apparaître cette cantine sur la plateforme <em>ma cantine</em> ?</span>
    </p>
    <p v-if="canteenInformations.isGroupe" class="fr-mb-0 fr-mt-2w">
      Attention : si vous archivez un groupe, les cantines seront uniquement dissociées du groupe, mais ne seront pas archivées.
    </p>
  </AppDeleteCard>
  <CanteenModalDelete :opened="showDeleteModal" @close="showDeleteModal = false" />
</template>
