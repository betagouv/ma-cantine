<script setup>
defineProps(["title", "icon", "buttonLabel"])
const emit = defineEmits(["click"])
</script>

<template>
  <div class="fr-background-alt--red-marianne fr-p-4w">
    <h3 class="fr-h6 fr-text-default--error fr-mb-2w">
      <span v-if="icon" :class="icon"></span>
      {{ title }}
    </h3>
    <div class="fr-grid-row">
      <div class="fr-col-12 fr-col-md-8">
        <slot />
      </div>
      <div class="fr-col-12 fr-col-md-4 fr-grid-row fr-grid-row--right fr-grid-row--top">
        <DsfrButton :label="buttonLabel" tertiary size="sm" class="fr-mt-2w fr-mt-md-0" @click="emit('click')" />
      </div>
    </div>
  </div>
</template>
