<script setup>
import { computed } from 'vue'
import { storeToRefs } from 'pinia'
import { useStoreCanteen } from '@/stores/canteen'
import tunnelTeledeclarationService from '@/services/tunnelTeledeclaration.js'
import cantines from '@/data/cantines.json'

const props = defineProps(["errors"])
const { canteenInformations } = storeToRefs(useStoreCanteen())
const badge = computed(() => {
  const count = props.errors.length
  const sentence = count > 1 ? 'erreurs détectées' : 'erreur détectée'
  return `${count} ${sentence}`
})

/* Labels */
const getTeledeclarationFieldLabel = (fieldName) => {
  const field = tunnelTeledeclarationService.getField(fieldName, canteenInformations.value)
  return field?.labelRecap || null
}

const getCanteenFieldLabel = (fieldName) => {
  const label = cantines[`${fieldName}Name`] ?? cantines[fieldName]
  return label || null
}

const getFieldLabel = (fieldName) => {
  return getTeledeclarationFieldLabel(fieldName) || getCanteenFieldLabel(fieldName) || fieldName
}
</script>

<template>
  <DsfrBadge :label="badge" type="error" />
  <ul>
    <li v-for="field in errors" :key="field" class="fr-text-default--error">
      <p class="fr-mb-0">
        erreur sur le champ <span class="ma-cantine--bold">« {{ getFieldLabel(field) }} »</span>
      </p>
    </li>
  </ul>
</template>
