<script setup>
import AppBadgeFieldOptional from "@/components/AppBadgeFieldOptional.vue"

const props = defineProps(["optional"])
</script>

<template>
  <DsfrCheckboxSet>
    <template #required-tip><AppBadgeFieldOptional v-if="props.optional" /></template>
  </DsfrCheckboxSet>
</template>
