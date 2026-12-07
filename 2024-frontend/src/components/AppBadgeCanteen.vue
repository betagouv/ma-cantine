<script setup>
import { computed } from "vue"

const props = defineProps(["canteen"])

const badge = computed(() => {
  const isGroupe = props.canteen?.isGroupe
  const isInGroupe = !!props.canteen?.groupe // satellite or site
  if (isGroupe) return { type: "warning", label: "Groupe" }
  else if (isInGroupe) return { type: "new", label: "Cantine en gestion groupée" }
  return { type: "new", label: "Cantine" }
})
</script>

<template>
  <DsfrBadge :label="badge.label" :type="badge.type" :noIcon="true" />
</template>
