<script setup>
import documentation from "@/data/documentation.json"
import AppHelpCard from "@/components/AppHelpCard.vue"
</script>

<template>
  <div class="fr-grid-row fr-grid-row--gutters fr-grid-row--top">
    <div class="fr-col-12 fr-col-md-7">
      <h2 class="fr-h5">Vos approvisionnements additionnels sont-ils liés à un ajout de couverts ?</h2>
      <p>
        Ce volet additionnel permet aux restaurants membres d’un groupe de télédéclarer des achats liés à des approvisionnements et/ou prestations non inclus dans la télédéclaration groupée (goûters, repas hors prestation groupée, pain, desserts, etc.).
      </p>
    </div>
    <div class="fr-col-12 fr-col-md-5">
      <AppHelpCard title="Informations utiles">
        <ul class="ma-cantine--unstyled-list fr-mb-0">
          <li class="fr-mb-1w">
            <a :href="documentation.calculerNombreCouverts" target="_blank">Aide au calcul de couvert</a>
          </li>
        </ul>
      </AppHelpCard>
    </div>
  </div>
</template>
