<script setup>
import AppBadgeFieldOptional from "@/components/AppBadgeFieldOptional.vue"

const props = defineProps(["optional"])
</script>

<template>
  <DsfrRadioButtonSet>
    <template #required-tip><AppBadgeFieldOptional v-if="props.optional" /></template>
  </DsfrRadioButtonSet>
</template>
