<script setup>
import { computed } from "vue"

const props = defineProps(["canteen", "noBadge"])

const badges = computed(() => {
  const isGroupe = props.canteen?.isGroupe
  const isInGroupe = !!props.canteen?.groupe // satellite or site
  const list = []
  if (isGroupe) list.push({ color: "blue-ecume", label: "Groupe" })
  else if (isInGroupe) list.push({ color: "orange-terre-battue", label: "Cantine en gestion groupée" })
  else list.push({ color: "green-tilleul-verveine", label: "Cantine" })
  if (props.canteen?.isPetiteStructure) list.push({ color: "green-menthe", label: "Petite structure éligible" })
  return list
})

const badgesLabel = computed(() => badges.value.map((badge) => badge.label).join(", "))
</script>

<template>
  <p v-if="noBadge" class="fr-text--xs fr-mb-0 ma-cantine--text-uppercase">{{ badgesLabel }}</p>
  <template v-else>
    <DsfrBadge v-for="badge in badges" :key="badge.label" :label="badge.label" type="none" :class="`fr-badge--${badge.color}`" :noIcon="true" />
  </template>
</template>
