<script setup>
import { computed } from "vue"
import { formatDate } from "@/utils"
import invitationsData from "@/data/invitations.json"
import documentation from "@/data/documentation.json"

const props = defineProps(["invitation"])

/* Invitation */
const id = computed(() => props.invitation.id)
const creationCanteenName = computed(() => props.invitation.creationCanteen.name)
const invitedCanteenName = computed(() => props.invitation.invitedCanteen.name)
const date = computed(() => formatDate(props.invitation.creationDate, { year: "numeric", month: "2-digit", day: "2-digit" }))
const isAddSatellite = computed(() => props.invitation.category === invitationsData.category.addSatellite)

/* Content */
const title = computed(() => {
  if (isAddSatellite.value) return `Le groupe « ${creationCanteenName.value} » invite la cantine « ${invitedCanteenName.value} » à rejoindre sa gestion groupée le ${date.value}`
  return ""
})

const answerInvitation = () => {
  console.log("Répondre à l'invitation", id.value)
}
</script>

<template>
  <div class="app-invitation-card fr-card fr-background-alt--blue-france fr-px-3w fr-py-2w">
    <div class="fr-grid-row">
      <div class="fr-col-12 fr-col-md-9">
        <p class="fr-text--bold fr-mb-0">{{ title }}</p>
        <p v-if="isAddSatellite" class="fr-mb-0 fr-text--sm fr-text-mention--grey">
          Le groupe déclarera les appros pour cette cantine et éventuellement les autres volets thématiques EGalim.
          <a :href="documentation.groupesRestaurantsSatellites" target="_blank">En&nbsp;savoir&nbsp;plus&nbsp;sur&nbsp;la&nbsp;gestion&nbsp;groupée</a>
        </p>
      </div>
      <div class="fr-col-12 fr-col-md-3 fr-grid-row fr-grid-row--right fr-grid-row--top">
        <DsfrButton primary label="Répondre à l'invitation" class="fr-mt-2w fr-mt-md-0" @click="answerInvitation" />
      </div>
    </div>
  </div>
</template>

<style lang="scss" scoped>
.app-invitation-card {
  border-left: 0.25rem solid var(--border-action-high-blue-france);
}
</style>
