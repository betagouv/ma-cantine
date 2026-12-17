<script setup>
import { computed } from "vue"
import { storeToRefs } from "pinia"
import { useStoreTeledeclaration } from "@/stores/teledeclaration"
import TunnelTeledeclarationCalloutField from "@/components/TunnelTeledeclarationCalloutField.vue"

const { diagnostic } = storeToRefs(useStoreTeledeclaration())
const coutRepas = computed(() => diagnostic.value.coutRepas ? `${diagnostic.value.coutRepas} €` : '-')
</script>

<template>
  <TunnelTeledeclarationCalloutField text="Le coût HT/couvert moyen représente :" :value="coutRepas">
    <template #introduction>
      <slot name="introduction" />
    </template>
  </TunnelTeledeclarationCalloutField>
</template>
