<script setup>
import { computed, ref } from "vue"
import canteensTableService from "@/services/canteensTable.js"

const props = defineProps(["rows", "singular", "plural", "noResults"])

/* Search */
const search = ref("")
const isSearching = ref(false)
const rowsDisplayed = computed(() => isSearching.value ? canteensTableService.searchCanteensBySiretOrSirenOrName(search.value, props.rows) : props.rows)

const updateSearch = () => {
  if (search.value.trim() === "") isSearching.value = false
}

const clickSearch = () => {
  isSearching.value = true
}

/* Count sentence */
const countSentence = computed(() => {
  const count = rowsDisplayed.value.length
  const number = getPrettyCount(count)
  if (!isSearching.value) return number
  return `${number} pour la recherche « ${search.value} »`
})

const getPrettyCount = (count) => {
  if (count === 0) return `${props.noResults} ${props.singular}`
  else if (count === 1) return `1 ${props.singular}`
  else return `${count} ${props.plural}`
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
  <slot v-if="rowsDisplayed.length > 0" :rows="rowsDisplayed" />
</template>
