<script setup>
import AppBadgeFieldOptional from "@/components/AppBadgeFieldOptional.vue"

const props = defineProps(["optional"])
</script>

<template>
  <DsfrSelect>
    <template #required-tip><AppBadgeFieldOptional v-if="props.optional" /></template>
  </DsfrSelect>
</template>
