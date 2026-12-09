<script setup>
const props = defineProps(["noMargin"])
</script>

<template>
  <DsfrBadge
    label="Optionnel"
    type="none"
    small
    class="app-badge-field-optional fr-badge--beige-gris-galet fr-badge--icon-left fr-icon-info-line"
    :class="{ 'fr-ml-1w': !props.noMargin }"
  />
</template>

<style scoped>
/* In a fieldset legend, DSFR adds an ::after to the last <p>, which the fr-icon class turns into a second icon */
.fr-badge.app-badge-field-optional::after {
  content: none;
}
</style>
