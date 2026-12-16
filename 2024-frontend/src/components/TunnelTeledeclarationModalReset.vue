<script setup>
defineProps(["opened"])
const emit = defineEmits(["close", "continue"])
</script>

<template>
  <DsfrModal
    :opened="opened"
    title="Êtes-vous sûr de vouloir réinitialiser vos réponses ?"
    @close="emit('close')"
  >
    <p>Toutes les réponses de cette page seront effacées.</p>
    <div class="ma-cantine--flex-end">
      <DsfrButton
        secondary
        label="Non, annuler"
        @click="emit('close')"
      />
      <DsfrButton
        primary
        icon="fr-icon-refresh-line"
        :icon-right="true"
        label="Oui, réinitialiser mes réponses"
        @click="emit('continue')"
      />
    </div>
  </DsfrModal>
</template>
