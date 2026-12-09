<script setup>
import { computed } from "vue"
import urlService from "@/services/urls.js"

const props = defineProps(["canteen"])

const img = "/static/images/illustration-page-publique.png"
const link = computed(() => ({ name: "CanteenPage", params: { canteenUrlComponent: urlService.getCanteenUrl(props.canteen) } }))
</script>

<template>
  <div v-if="!canteen.isGroupe">
    <DsfrCard
      :horizontal="true"
      size="lg"
      title="Consulter la page publique de ma cantine"
      description="Partagez les résultats de votre progression EGalim via votre page publique dédiée."
      :link="link"
      :img-src="img"
      alt-img="Image illustrative d'un chef de cuisine avec son ordinateur et une médaille dorée"
    />
  </div>
</template>
