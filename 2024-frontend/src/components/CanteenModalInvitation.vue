<script setup>
import { ref, computed } from "vue"
import { storeToRefs } from "pinia"
import { useRootStore } from "@/stores/root.js"
import { useStoreInvitations } from "@/stores/invitations.js"
import { useStoreCampaignDates } from "@/stores/campaignDates.js"
import { getDefaultErrorMessage } from "@/services/api.js"
import urlService from "@/services/urls.js"
import canteensActionsService from "@/services/canteensActions.js"
import AppLinkRouter from "@/components/AppLinkRouter.vue"

const props = defineProps(["opened", "invitation", "canteenAction"])
const emit = defineEmits(["close", "accept"])
const rootStore = useRootStore()
const invitationsStore = useStoreInvitations()
const campaignDatesStore = useStoreCampaignDates()
const { currentCampaignIsOpen } = storeToRefs(campaignDatesStore)
const loading = ref(false)
const errorMessage = ref(null)

/* Content */
const creationCanteenName = computed(() => props.invitation?.creationCanteen.name)
const invitedCanteenName = computed(() => props.invitation?.invitedCanteen.name)
const title = computed(() => `Souhaitez-vous que la cantine «\u00A0${invitedCanteenName.value}\u00A0» rejoigne le groupe «\u00A0${creationCanteenName.value}\u00A0»\u00A0?`)

/* Teledeclaration: a canteen that teledeclared cannot join a groupe during the campaign (see validate_invitation_accept) */
const isTeledeclared = computed(() => canteensActionsService.isTeledeclared(props.canteenAction))
const cannotAcceptBecauseTeledeclared = computed(() => currentCampaignIsOpen.value && isTeledeclared.value)
const cancelTeledeclarationLink = computed(() => ({
  name: "GestionnaireCantineTeledeclarationEnCours",
  params: { canteenUrlComponent: urlService.getCanteenUrl(props.invitation.invitedCanteen) },
  hash: "#annuler-teledeclaration",
}))

/* Actions */
const close = () => {
  errorMessage.value = null
  emit("close")
}

const acceptInvitation = () => {
  loading.value = true
  invitationsStore
    .acceptInvitation(props.invitation.id)
    .then((response) => {
      if (response?.status === "error" || response instanceof Error) displayError(response)
      else {
        displaySuccess("Invitation acceptée", `La cantine « ${invitedCanteenName.value} » a rejoint le groupe « ${creationCanteenName.value} ».`)
        emit("accept", props.invitation)
      }
    })
    .finally(() => {
      loading.value = false
    })
}

const declineInvitation = () => {
  loading.value = true
  invitationsStore
    .declineInvitation(props.invitation.id)
    .then((response) => {
      if (response?.status === "error" || response instanceof Error) displayError(response)
      else displaySuccess("Invitation déclinée", `La cantine « ${invitedCanteenName.value} » n'a pas rejoint le groupe « ${creationCanteenName.value} ».`)
    })
    .finally(() => {
      loading.value = false
    })
}

const displaySuccess = (title, message) => {
  rootStore.notify({ status: "success", title, message })
  close()
}

const displayError = (error) => {
  errorMessage.value = error?.message || getDefaultErrorMessage()
}
</script>

<template>
  <DsfrModal
    :opened="opened"
    :title="title"
    @close="close"
  >
    <p>
      <span class="fr-text--bold">En acceptant l’invitation,</span>
      vous rattachez votre cantine au groupe et autorisez son gestionnaire à télédéclarer pour votre compte vos approvisionnements et, le cas échéant, les autres volets de la loi EGalim. Vous pourrez toujours ajouter des approvisionnements et renseigner ou modifier les autres volets.
    </p>
    <p v-if="currentCampaignIsOpen">
      Attention si vous avez déjà télédéclaré, vous devrez annuler votre déclaration avant de rejoindre le groupe.
    </p>
    <p>
      <span class="fr-text--bold">En déclinant l’invitation,</span>
      votre cantine restera indépendante du groupe. Vous devrez renseigner vous-même le volet obligatoire sur les approvisionnements et pourrez compléter les autres volets, qui sont facultatifs.
    </p>
    <p class="fr-text--bold fr-mb-0">Souhaitez-vous rejoindre le groupe ?</p>
    <p v-if="cannotAcceptBecauseTeledeclared" class="fr-message fr-message--error fr-mt-1w">
      <span>
        La cantine a déjà télédéclaré. Rendez-vous sur sa page
        <AppLinkRouter :to="cancelTeledeclarationLink" @click="close" title="pour annuler la télédéclaration" />
        avant de pouvoir rejoindre le groupe.
      </span>
    </p>
    <p v-if="errorMessage" class="fr-error-text fr-mb-0">{{ errorMessage }}</p>
    <div v-else class="ma-cantine--flex-end fr-mt-2w">
      <DsfrButton
        secondary
        label="Non, décliner"
        :disabled="loading"
        @click="declineInvitation"
      />
      <DsfrButton
        primary
        label="Oui, accepter"
        :disabled="loading || cannotAcceptBecauseTeledeclared"
        @click="acceptInvitation"
      />
    </div>
  </DsfrModal>
</template>
