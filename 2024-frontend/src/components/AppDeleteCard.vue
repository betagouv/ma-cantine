<script setup>
defineProps(["title", "icon", "buttonLabel"])
const emit = defineEmits(["click"])
</script>

<template>
  <div class="fr-container fr-background-alt--red-marianne fr-p-4w">
    <h3 class="fr-h6 fr-text-default--error fr-mb-2w">
      <span v-if="icon" :class="icon"></span>
      {{ title }}
    </h3>
    <slot />
    <DsfrButton :label="buttonLabel" tertiary class="fr-mt-2w" @click="emit('click')" />
  </div>
</template>
