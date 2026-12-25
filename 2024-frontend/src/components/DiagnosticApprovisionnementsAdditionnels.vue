<script setup>
import { computed } from "vue"
import { storeToRefs } from "pinia"
import { useStoreTeledeclaration } from "@/stores/teledeclaration.js"
import AppBannerOSASmall from "@/components/AppBannerOSASmall.vue"
const emit = defineEmits(["click"])

/* Teledeclaration */
const teledeclarationStore = useStoreTeledeclaration()
const { hasDiagnostic, isTeledeclared } = storeToRefs(teledeclarationStore)

/* Button */
const button = computed(() => {
  if (hasDiagnostic.value) return { label: "Reprendre mes approvisionnements additionnels" }
  return { label: "Ajouter des approvisionnements additionnels", icon: "fr-icon-add-line" }
})
</script>

<template>
  <div v-if="!isTeledeclared" class="diagnostic-approvisionnements-additionnels">
    <div class="fr-card fr-p-4w">
      <div class="ma-cantine--flex-between ma-cantine--flex-gap-2 fr-mb-2w">
        <h3 class="fr-h6 fr-mb-0">Vous souhaitez ajouter des approvisionnements additionnels ?</h3>
        <DsfrButton
          primary
          :label="button.label"
          :icon="button.icon"
          class="ma-cantine--flex-shrink-0"
          @click="emit('click')"
        />
      </div>
      <p class="fr-text-mention--grey">
        Vous pouvez déclarer les achats alimentaires qui ne sont pas inclus dans la télédéclaration de votre groupe (goûters, repas hors prestation groupée, pain, desserts, etc.).
      </p>
      <DsfrAlert v-if="hasDiagnostic" type="error" small>
        <p>
          <span class="fr-text--bold">Attention vous n’avez pas télédéclaré vos approvisionnements additionnels.</span>
          Ils ne s’afficheront pas dans votre page publique tans que vous n’avez pas valider votre télédéclaration.
        </p>
      </DsfrAlert>
      <AppBannerOSASmall v-else>
        Bon à savoir : enregistrez vos achats additionnels au fil de l'année grâce à l'outil de suivi des achats.
      </AppBannerOSASmall>
    </div>
  </div>
</template>
