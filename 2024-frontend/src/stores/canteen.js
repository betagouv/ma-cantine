import { defineStore } from "pinia"
import { ref } from "vue"
import canteenService from "@/services/canteens.js"

const useStoreCanteen = defineStore("canteen", () => {
  const canteenInformations = ref(null)
  const canteenSavedId = ref(null)

  /* Init store with canteen informations */
  async function initStore(canteenId) {
    if (canteenSavedId.value === canteenId) return
    const canteen = await canteenService.fetchCanteen(canteenId)
    canteenInformations.value = {
      ...canteen,
      isGroupe: canteen.productionType === "groupe",
    }
    canteenSavedId.value = canteenId
  }

  /* Set one value */
  function setValue(name, value) {
    if (!canteenInformations.value) return
    canteenInformations.value[name] = value
  }

  /* Empty store */
  function deleteStore() {
    canteenInformations.value = null
    canteenSavedId.value = null
  }

  /* Force refresh store */
  function refreshStore() {
    canteenSavedId.value = null
  }

  return {
    canteenInformations,
    initStore,
    setValue,
    deleteStore,
    refreshStore,
  }
})

export { useStoreCanteen }
