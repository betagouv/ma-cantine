<script setup>
import { computed, ref, watch } from "vue"
import canteensTableService from "@/services/canteensTable.js"

const props = defineProps(["canteens"])
const emit = defineEmits(["filter"])

/* Search */
const search = ref("")
const isSearching = ref(false)
const canteensDisplayed = computed(() => isSearching.value ? canteensTableService.searchCanteensBySiretOrSirenOrName(search.value, props.canteens) : props.canteens)
watch(canteensDisplayed, (canteens) => emit("filter", canteens), { immediate: true })

const updateSearch = () => {
  if (search.value.trim() === "") isSearching.value = false
}

const clickSearch = () => {
  isSearching.value = true
}

/* Count sentence */
const countSentence = computed(() => {
  const count = canteensDisplayed.value.length
  const number = getPrettyCount(count)
  if (!isSearching.value) return number
  return `${number} pour la recherche « ${search.value} »`
})

const getPrettyCount = (count) => {
  if (count === 0) return "Aucune cantine"
  else if (count === 1) return "1 cantine"
  else return `${count} cantines`
}
</script>

<template>
  <div class="fr-grid-row fr-mb-2w fr-grid-row--middle">
    <div class="fr-col-12 fr-col-md-6">
      <p class="fr-mb-md-0">{{ countSentence }}</p>
    </div>
    <div class="fr-col-12 fr-col-md-6">
      <DsfrSearchBar
        v-model="search"
        label="Rechercher"
        button-text="Rechercher"
        placeholder="Rechercher par le nom, siret ou siren de l'établissement"
        @update:modelValue="updateSearch"
        @search="clickSearch"
      />
    </div>
  </div>
</template>
