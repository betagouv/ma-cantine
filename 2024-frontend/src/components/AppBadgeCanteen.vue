<script setup>
import { computed } from "vue"

const props = defineProps(["canteen", "noBadge"])

const badge = computed(() => {
  const isGroupe = props.canteen?.isGroupe
  const isInGroupe = !!props.canteen?.groupe // satellite or site
  if (isGroupe) return { type: "warning", label: "Groupe" }
  else if (isInGroupe) return { type: "new", label: "Cantine en gestion groupée" }
  return { type: "new", label: "Cantine" }
})
</script>

<template>
  <p v-if="noBadge" class="fr-text--xs fr-mb-0 ma-cantine--text-uppercase">{{ badge.label }}</p>
  <DsfrBadge v-else :label="badge.label" :type="badge.type" :noIcon="true" />
</template>
