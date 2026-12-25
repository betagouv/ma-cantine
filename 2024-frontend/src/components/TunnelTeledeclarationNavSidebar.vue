<script setup>
import { computed } from "vue"
import { useRoute, useRouter } from "vue-router"
import { storeToRefs } from "pinia"
import { useStoreTeledeclaration } from "@/stores/teledeclaration"
import AppBadgeSiretSiren from "@/components/AppBadgeSiretSiren.vue"
import AppBadgeCanteen from "@/components/AppBadgeCanteen.vue"
import AppSeparator from "@/components/AppSeparator.vue"
import AppHelpCard from "@/components/AppHelpCard.vue"
import TunnelTeledeclarationIconCheck from "@/components/TunnelTeledeclarationIconCheck.vue"
import documentation from "@/data/documentation.json"
import tunnelTeledeclarationFields from "@/data/tunnelTeledeclarationFields.json"

const props = defineProps(["canteen", "nav", "active", "displayTeledeclaredBadge"])
const router = useRouter()
const route = useRoute()
const emit = defineEmits(["save"])
const storeTeledeclaration = useStoreTeledeclaration()
const { diagnostic } = storeToRefs(storeTeledeclaration)
const isInGroupe = computed(() => !!props.canteen?.groupe)

/* Badge */
const diagnosticTypeLabel = computed(() => {
  const isSaisieVisited = storeTeledeclaration.isPageVisited({ slug: "saisie", volet: "approvisionnement" })
  if (!diagnostic.value?.diagnosticType || !isSaisieVisited) return null
  const options = tunnelTeledeclarationFields.diagnosticType.options
  return options.find((option) => option.value === diagnostic.value.diagnosticType)?.valueDisplay
})

/* Navigation */
const generateNav = (name) => {
  const list = props.nav[name]
  const activeIndex = list.findIndex(item => item.to.name === props.active)
  const links = []

  for (let i = 0; i < list.length; i++) {
    const isCurrent = i === activeIndex
    const meta = router.resolve(list[i].to).meta
    links.push({
      disabled: activeIndex === -1,
      type: isCurrent ? 'secondary' : 'tertiary',
      label: list[i].title,
      to: list[i].to,
      icon: list[i].icon,
      pageName: list[i].to.name,
      volet: meta.volet,
    })
  }
  return links
}

const approvisementsNav = computed(() => generateNav('approvisionnements'))
const thematiquesNav = computed(() => generateNav('thematiques'))
const currentPageInApprovisionnements = computed(() => route.meta.volet === "approvisionnement")

const goToThematique = (link) => {
  if (currentPageInApprovisionnements.value) emit("save", { page: link.pageName, checkErrors: true })
  else router.push(link.to)
}
</script>

<template>
  <div class="tunnel-teledeclaration-nav-sidebar fr-background-alt--blue-france fr-pb-4w">
    <div class="fr-pt-4w fr-pr-4w ma-cantine--sticky__top">
      <div class="ma-cantine--z-index-1">
        <div class="fr-mb-4w">
          <h2 class="fr-h4 fr-mb-1w">{{ canteen?.name }}</h2>
          <div>
            <AppBadgeCanteen :canteen="canteen" class="fr-mr-1v fr-mb-1v" />
            <DsfrBadge :label="`ID : ${canteen?.id}`" type="neutral" class="fr-mr-1v fr-mb-1v" />
            <AppBadgeSiretSiren :canteen="canteen" />
          </div>
        </div>
        <AppSeparator class="fr-mb-2w" />
        <div>
          <h3 class="fr-text--sm ma-cantine--text-uppercase fr-mb-1w">{{ isInGroupe ? "Approvisionnements additionnels" : "Approvisionnements" }}</h3>
          <div v-if="diagnosticTypeLabel && !displayTeledeclaredBadge && !isInGroupe" class="fr-mb-1w fr-mt-n1w">
            <DsfrBadge :label="diagnosticTypeLabel" no-icon type="info" small />
          </div>
          <DsfrBadge v-if="displayTeledeclaredBadge" label="Télédéclaré" type="success" />
          <nav v-else class="tunnel-teledeclaration-nav-sidebar__nav">
            <DsfrButton
              v-for="link in approvisementsNav"
              :key="link.to.name"
              :[link.type]="true"
              class="tunnel-teledeclaration-nav-sidebar__link fr-background-default--grey"
              @click="emit('save', { page: link.pageName, checkErrors: true })"
            >
              <TunnelTeledeclarationIconCheck v-if="!link.icon" type="page" :name="link.pageName" class="fr-mr-1w" />
              <span v-else :class="`${link.icon} ma-cantine--icon-xs`" ></span>
              {{ link.label }}
            </DsfrButton>
          </nav>
        </div>
        <AppSeparator class="fr-my-2w" />
        <div>
          <h3 class="fr-text--sm ma-cantine--text-uppercase fr-mb-1w">
            Volets thématiques
          </h3>
          <nav class="tunnel-teledeclaration-nav-sidebar__nav">
            <DsfrButton
              v-for="link in thematiquesNav"
              :key="link.to.name"
              :[link.type]="true"
              class="tunnel-teledeclaration-nav-sidebar__link fr-background-default--grey"
              @click="goToThematique(link)"
            >
              <TunnelTeledeclarationIconCheck type="volet" :name="link.volet" class="fr-mr-1w" />
              {{ link.label }}
            </DsfrButton>
          </nav>
        </div>
        <div class="fr-mt-2w ma-cantine--sticky__bottom">
          <AppHelpCard title="Centre d’aide" content="Votre télédéclaration pas à pas" class="tunnel-teledeclaration-nav-sidebar__help-card">
            <a :href="documentation.teledeclaration" target="_blank">Je consulte l’aide</a>
          </AppHelpCard>
        </div>
      </div>
    </div>
  </div>
</template>

<style lang="scss" scoped>
.tunnel-teledeclaration-nav-sidebar {
  position: relative;
  &:before {
    content: "";
    position: absolute;
    top: 0;
    right: 0;
    width: 100vw;
    height: 100%;
    background-color: inherit;
  }

  &__nav {
    display: flex;
    flex-direction: column;
    gap: 0.5rem;
  }

  &__link {
    width: 100%;
  }

  &__help-card {
    background-color: transparent !important;
  }
}
</style>
