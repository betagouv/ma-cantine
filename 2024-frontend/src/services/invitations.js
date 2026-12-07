import { verifyResponse } from "@/services/api.js"
import invitationsData from "@/data/invitations.json"

const createGroupInvitation = (canteenId, satelliteId) => {
  return fetch("/api/v1/invitations/", {
    method: "POST",
    headers: {
      "X-CSRFToken": window.CSRF_TOKEN || "",
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      category: invitationsData.category.addSatellite,
      creationCanteen: canteenId,
      invitedCanteen: satelliteId,
    }),
  })
    .then(verifyResponse)
    .then((response) => response)
    .catch((e) => e)
}

const getGroupInvitations = (canteenId) => {
  return fetch(`/api/v1/invitations/?category=${invitationsData.category.addSatellite}&creation_canteen=${canteenId}`, {
    method: "GET",
    headers: {
      "X-CSRFToken": window.CSRF_TOKEN || "",
    },
  })
    .then(verifyResponse)
    .then((response) => response)
    .catch((e) => e)
}

const getPendingGroupInvitations = (canteenId) => {
  return fetch(`/api/v1/invitations/?category=${invitationsData.category.addSatellite}&creation_canteen=${canteenId}&status=${invitationsData.status.sent}`, {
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
  return fetch(`/api/v1/invitations/?direction=${invitationsData.direction.received}`, {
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

const acceptInvitation = (invitationId) => {
  return fetch(`/api/v1/invitations/${invitationId}/accept/`, {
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

const declineInvitation = (invitationId) => {
  return fetch(`/api/v1/invitations/${invitationId}/decline/`, {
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
  getPendingGroupInvitations,
  getReceivedInvitations,
  cancelInvitation,
  acceptInvitation,
  declineInvitation,
}
