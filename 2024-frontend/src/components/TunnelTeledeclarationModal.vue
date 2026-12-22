<script setup>
import { computed, onMounted, ref } from 'vue'
import { storeToRefs } from 'pinia'
import { useRouter } from 'vue-router'
import { useRootStore } from '@/stores/root'
import { useStoreTeledeclaration } from '@/stores/teledeclaration'
import { useStoreCanteen } from '@/stores/canteen'
import invitationsService from '@/services/invitations.js'
import AppLinkRouter from '@/components/AppLinkRouter.vue'

const opened = defineModel(['opened'])
const emit = defineEmits(['close'])
const rootStore = useRootStore()
const router = useRouter()

/* Teledeclaration */
const storeTeledeclaration = useStoreTeledeclaration()
const { diagnostic } = storeToRefs(storeTeledeclaration)

/* Canteen */
const storeCanteen = useStoreCanteen()
const { canteenInformations } = storeToRefs(storeCanteen)
const isGroupe = computed(() => canteenInformations.value?.isGroupe)
const isInGroupe = computed(() => !!canteenInformations.value?.groupe)
const title = computed(() => {
  if (isInGroupe.value) return 'Télédéclarer mes approvisionnements additionnels'
  if (!isGroupe.value) return 'Plus qu’une étape pour valider votre télédéclaration'
  const count = canteenInformations.value.satellitesCount
  const restaurants = count > 1 ? `vos ${count} restaurants` : 'votre restaurant'
  return `Plus qu’une étape pour télédéclarer ${restaurants}`
})

/* Invitations */
const pendingInvitationsCount = ref(0)
const updatePendingInvitationsCount = () => {
  invitationsService.getPendingGroupInvitations(canteenInformations.value.id).then((response) => {
    if (!Array.isArray(response)) return rootStore.notifyServerError(response)
    pendingInvitationsCount.value = response.length
  })
}

onMounted(() => {
  if (isGroupe.value) updatePendingInvitationsCount()
})

/* Modale */
const checkBoxeConfirmed = ref(false)
const checkboxeCGU = ref(false)
const loading = ref(false)
const modalActions = computed(() => [
  {
    label: loading.value ? 'Télédéclaration en cours...' : 'Télédéclarer ces données',
    icon: 'ri-send-plane-line',
    disabled: !checkBoxeConfirmed.value || !checkboxeCGU.value || loading.value,
    onClick: teledeclare,
  },
  {
    label: 'Annuler',
    secondary: true,
    onClick: closeModal,
  },
])

const closeModal = () => {
  checkBoxeConfirmed.value = false
  checkboxeCGU.value = false
  loading.value = false
  emit('close')
}

/* Teledeclare */
const teledeclare = () => {
  if (!diagnostic.value) return
  loading.value = true
  storeTeledeclaration
    .teledeclare()
    .then((response) => {
      if (response?.status === 'error' || response instanceof Error) displayError(response)
      else {
        router.push({ name: 'GestionnaireTunnelApproTeledeclares' })
      }
    })
    .catch((e) =>  displayError(e))
    .finally(() => {
      loading.value = false
    })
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
    size="xl"
    @close="closeModal"
    :actions="modalActions"
  >
    <DsfrAlert v-if="pendingInvitationsCount > 0" type="info" small class="fr-mb-3w">
      {{ pendingInvitationsCount }} {{ pendingInvitationsCount > 1 ? 'cantines n’ont pas accepté leur invitation' : 'cantine n’a pas accepté son invitation' }} à rejoindre le groupe, en télédéclarant vos données {{ pendingInvitationsCount > 1 ? 'ces cantines ne pourront' : 'cette cantine ne pourra plus' }} accepter l'invitation.
      <AppLinkRouter :to="{ name: 'GestionnaireCantineGroupe', query: { tab: 'cantines-invitees' } }" title="Accéder à la page des cantines invitées" />
    </DsfrAlert>
    <template v-if="isInGroupe">
      <p>
        Vos approvisionnements additionnels seront ajoutés à ceux déclarés par votre groupe, sans modifier la télédéclaration de ce dernier.
        <br />
        Ils seront pris en compte dans votre justificatif de télédéclaration.
      </p>
      <p>
        Vous pourrez modifier votre télédéclaration d'approvisionnements additionnels jusqu'à la fin de la campagne de correction.
      </p>
    </template>
    <template v-else>
      <p v-if="isGroupe">
        Vous allez effectuer une déclaration pour l’ensemble des cantines de votre groupe. Les cantines de votre groupe pourront ajouter des approvisionnements additionnels et compléter les volets thématiques.
      </p>
      <p>
        Une fois votre télédéclaration effectuée, vous retrouverez votre justificatif de télédéclaration et la synthèse de votre positionnement par rapport aux obligations de la loi dans la page de votre {{ isGroupe ? 'groupe' : 'cantine' }}.
      </p>
      <p>
        Votre télédéclaration reste modifiable jusqu'à la fin de la campagne de correction. Passé ce délai, si vous constatez des erreurs, il vous sera uniquement possible de masquer les données de votre télédéclaration affichées sur votre page publique.
      </p>
    </template>
    <DsfrCheckbox
      v-model="checkBoxeConfirmed"
      name="checkBoxeConfirmed"
      label="Je déclare sur l'honneur la véracité de ces informations"
    />
    <DsfrCheckbox
      v-model="checkboxeCGU"
      name="checkboxeCGU"
      label="J’ai lu et j’accepte les Conditions Générales d’Utilisation de mes données personnelles"
    >
      <template #label>
        <span>
          J’ai lu et j’accepte les <AppLinkRouter title="Conditions Générales d’Utilisation" :to="{ name: 'ConditionsGeneralesUtilisation' }" :is-blank="true" /> de mes <AppLinkRouter title="données personnelles" :to="{ name: 'DonneesPersonnelles' }" :is-blank="true" />
        </span>
      </template>
    </DsfrCheckbox>
  </DsfrModal>
</template>
