<script setup>
import AppBadgeFieldOptional from "@/components/AppBadgeFieldOptional.vue"

/* DsfrInputGroup does not forward its slots to DsfrInput: render the input here to display the optional badge */
defineOptions({ inheritAttrs: false })
const props = defineProps(["optional", "optionalNoMargin", "errorMessage", "wrapperClass"])
</script>

<template>
  <DsfrInputGroup :error-message="props.errorMessage" :wrapper-class="props.wrapperClass">
    <template #before-input><slot name="before-input" /></template>
    <template #default="{ isInvalid, descriptionId }">
      <DsfrInput v-bind="$attrs" :is-invalid="isInvalid" :description-id="descriptionId">
        <template #required-tip><AppBadgeFieldOptional v-if="props.optional" :no-margin="props.optionalNoMargin" /></template>
      </DsfrInput>
    </template>
  </DsfrInputGroup>
</template>
