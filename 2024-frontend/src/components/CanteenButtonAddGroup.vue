<script setup>
import { ref } from "vue"
import invitationsService from "@/services/invitations"

const props = defineProps(["satId", "groupId"])
const emit = defineEmits(["invitationSent"])
const loading = ref(false)
const error = ref(false)

/* Send invitation */
const label = ref("Inviter à rejoindre mon groupe")
const sendInvitation = () => {
  loading.value = true
  error.value = false
  label.value = "Envoi en cours..."
  invitationsService
    .createInvitation("ADD_SATELLITE", props.groupId, props.satId)
    .then((response) => {
      if (response.status === "error") displayError(response)
      else emit("invitationSent")
    })
    .catch(displayError)
}

const displayError = (serverError) => {
  loading.value = true
  error.value = serverError.message
}
</script>

<template>
  <div v-if="error" class="fr-error-text">{{ error }}</div>
  <DsfrButton v-else secondary :label="label" @click="sendInvitation()" :disabled="loading" />
</template>
