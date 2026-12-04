import { verifyResponse } from "@/services/api.js"

const createGroupInvitation = (canteenId, satelliteId) => {
  return fetch("/api/v1/invitations/", {
    method: "POST",
    headers: {
      "X-CSRFToken": window.CSRF_TOKEN || "",
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      category: "ADD_SATELLITE",
      creationCanteen: canteenId,
      invitedCanteen: satelliteId,
    }),
  })
    .then(verifyResponse)
    .then((response) => response)
    .catch((e) => e)
}

const getGroupInvitations = (canteenId) => {
  return fetch(`/api/v1/invitations/?category=ADD_SATELLITE&creation_canteen=${canteenId}`, {
    method: "GET",
    headers: {
      "X-CSRFToken": window.CSRF_TOKEN || "",
    },
  })
    .then(verifyResponse)
    .then((response) => response)
    .catch((e) => e)
}

const getReceivedInvitations = () => {
  return fetch("/api/v1/invitations/?direction=RECEIVED", {
    method: "GET",
    headers: {
      "X-CSRFToken": window.CSRF_TOKEN || "",
    },
  })
    .then(verifyResponse)
    .then((response) => response)
    .catch((e) => e)
}

const cancelInvitation = (invitationId) => {
  return fetch(`/api/v1/invitations/${invitationId}/cancel/`, {
    method: "POST",
    headers: {
      "X-CSRFToken": window.CSRF_TOKEN || "",
      "Content-Type": "application/json",
    },
  })
    .then(verifyResponse)
    .then((response) => response)
    .catch((e) => e)
}

export default {
  createGroupInvitation,
  getGroupInvitations,
  getReceivedInvitations,
  cancelInvitation,
}
