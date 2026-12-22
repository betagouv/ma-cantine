<script setup>
import AppBannerOSASmall from "@/components/AppBannerOSASmall.vue"
const emit = defineEmits(["click"])
</script>

<template>
  <div class="diagnostic-approvisionnements-additionnels">
    <div class="fr-card fr-p-4w">
      <div class="ma-cantine--flex-between ma-cantine--flex-gap-2 fr-mb-2w">
        <h3 class="fr-h6 fr-mb-0">Vous souhaitez ajouter des approvisionnements additionnels ?</h3>
        <DsfrButton
          primary
          label="Ajouter des approvisionnements additionnels"
          icon="fr-icon-add-line"
          class="ma-cantine--flex-shrink-0"
          @click="emit('click')"
        />
      </div>
      <p class="fr-text-mention--grey">
        Vous pouvez déclarer les achats alimentaires qui ne sont pas inclus dans la télédéclaration de votre groupe (goûters, repas hors prestation groupée, pain, desserts, etc.).
      </p>
      <AppBannerOSASmall>
        Bon à savoir : enregistrez vos achats additionnels au fil de l'année grâce à l'outil de suivi des achats.
      </AppBannerOSASmall>
    </div>
  </div>
</template>
