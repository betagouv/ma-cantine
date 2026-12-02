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

  /* Get */
  function getReceivedInvitationsPendingByCanteen(canteenId) {
    return receivedInvitationsPending.value.filter((invitation) => invitation.invitedCanteen.id === canteenId)
  }

  /* Answer */
  async function acceptInvitation(invitationId) {
    const response = await invitationsService.acceptInvitation(invitationId)
    if (isError(response)) return response
    await fetchReceivedInvitations()
    return response
  }

  async function declineInvitation(invitationId) {
    const response = await invitationsService.declineInvitation(invitationId)
    if (isError(response)) return response
    await fetchReceivedInvitations()
    return response
  }

  const isError = (response) => response?.status === "error" || response instanceof Error

  /* Empty store */
  function deleteStore() {
    receivedInvitations.value = []
  }

  return {
    receivedInvitations,
    receivedInvitationsPending,
    initStore,
    fetchReceivedInvitations,
    getReceivedInvitationsPendingByCanteen,
    acceptInvitation,
    declineInvitation,
    deleteStore,
  }
})

export { useStoreInvitations }
