import { defineStore } from "pinia"
import { computed, ref } from "vue"
import invitationsService from "@/services/invitations.js"
import invitationsData from "@/data/invitations.json"

const useStoreInvitations = defineStore("invitations", () => {
  const receivedInvitations = ref([])
  const receivedInvitationsPending = computed(() => receivedInvitations.value.filter((invitation) => invitation.status === invitationsData.status.sent))

  /* Init store with the invitations received by the user */
  async function initStore() {
    await fetchReceivedInvitations()
  }

  /* Fetch */
  async function fetchReceivedInvitations() {
    const response = await invitationsService.getReceivedInvitations()
    receivedInvitations.value = Array.isArray(response) ? response : []
  }

  /* Empty store */
  function deleteStore() {
    receivedInvitations.value = []
  }

  return {
    receivedInvitations,
    receivedInvitationsPending,
    initStore,
    fetchReceivedInvitations,
    deleteStore,
  }
})

export { useStoreInvitations }
