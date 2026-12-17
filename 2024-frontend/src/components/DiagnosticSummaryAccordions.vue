<script setup>
import { ref } from "vue"
import { useRouter } from "vue-router"
import AppLinkRouter from "@/components/AppLinkRouter.vue"
import DiagnosticSummaryAppro from "@/components/DiagnosticSummaryAppro.vue"
import DiagnosticSummaryThematiques from "@/components/DiagnosticSummaryThematiques.vue"
import DiagnosticModalEditApprovisionnements from "@/components/DiagnosticModalEditApprovisionnements.vue"

const props = defineProps(['volets', 'isTeledeclared', 'diagnosticRecap'])
const activeAccordion = ref(-1)

/* Navigation */
const router = useRouter()
const goToPage = (page) => router.push(page)
const showCancelModal = ref(false)

/* Sentence */
const getSentence = (volet) => {
  if (volet.isFilled && !volet.hasErrors && !volet.isAppro) return "Volet complété mais non télédéclaré."
  if (volet.isFilled && !volet.hasErrors) return "Volet non télédéclaré."
  if (volet.isFilled && volet.hasErrors && !volet.isAppro) return "Volet en attente de finalisation."
  if (volet.isFilled && volet.hasErrors) return "Volet en attente de correction."
  return "Volet non renseigné."
}

const isVoletTeledeclared = (volet) => {
  if (props.isTeledeclared && volet.isAppro) return true
  if (props.isTeledeclared && !volet.isAppro && !volet.hasErrors && volet.isFilled) return true
  return false
}

/* Badge */
const getBadge = (volet) => {
  if (isVoletTeledeclared(volet)) return { label: volet.isAppro ? "Télédéclaré" : "Volet télédéclaré", type: "success" }
  if (volet.hasErrors && volet.isAppro) return { label: "Erreurs", type: "error" }
  if (volet.hasErrors) return { label: "Volet non finalisé", type: "error" }
  if (volet.isFilled && !volet.isAppro) return { label: "Volet complété", type: "neutral" }
  return { label: volet.isAppro ? "Non télédéclaré" : "Volet non renseigné", type: "neutral" }
}
</script>
<template>
  <DsfrAccordionsGroup v-model="activeAccordion" class="diagnostic-summary-accordions">
    <DsfrAccordion
      v-for="(volet, index) in volets"
      :key="volet.title"
      :id="`diagnostic-summary-accordion-${index}`"
      :title="volet.title"
    >
      <template #title>
        <span class="ma-cantine--flex-start ma-cantine--flex-gap-1">
          <component :is="volet.macaron" :is-disabled="!volet.hasMacaron" class="diagnostic-summary-accordions__image" />
          {{ volet.title }}
          <DsfrBadge :label="getBadge(volet).label" :type="getBadge(volet).type" />
        </span>
      </template>
      <p v-if="!isVoletTeledeclared(volet)" class="fr-mb-0">
        <span class="fr-text--bold">{{ getSentence(volet) }}</span>
        <br>
        Consulter le volet <AppLinkRouter :to="volet.page" :title="volet.title.toLowerCase()"/>
      </p>
      <DiagnosticSummaryAppro
        v-if="volet.isAppro && isTeledeclared"
        :diagnostic-recap="diagnosticRecap"
      />
      <DiagnosticSummaryThematiques
        v-else-if="isTeledeclared && isVoletTeledeclared(volet)"
        :diagnostic-recap="diagnosticRecap"
        :volet-key="volet.key"
      />
      <div v-if="isVoletTeledeclared(volet)" class="ma-cantine--flex-end fr-mt-2w">
        <DsfrButton v-if="volet.isAppro" @click="showCancelModal = true" secondary label="Modifier mes approvisionnements" icon="fr-icon-edit-line" size="sm"/>
        <DsfrButton v-else @click="goToPage(volet.page)" secondary :label="`Modifier le volet ${volet.title.toLowerCase()}`" icon="fr-icon-edit-line" size="sm"/>
      </div>
    </DsfrAccordion>
  </DsfrAccordionsGroup>
  <DiagnosticModalEditApprovisionnements :opened="showCancelModal" @close="showCancelModal = false" />
</template>

<style lang="scss" scoped>
.diagnostic-summary-accordions {
  &__image {
    flex: 0 0 auto;
    width: 2rem;
    height: 2rem;
  }
}
</style>
