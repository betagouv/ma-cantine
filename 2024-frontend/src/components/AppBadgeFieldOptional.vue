<template>
  <DsfrBadge
    label="Optionnel"
    type="none"
    small
    class="app-badge-field-optional fr-badge--beige-gris-galet fr-badge--icon-left fr-icon-info-line"
  />
</template>

<style scoped>
/* In a fieldset legend, DSFR adds an ::after to the last <p>, which the fr-icon class turns into a second icon */
.fr-badge.app-badge-field-optional::after {
  content: none;
}
</style>
