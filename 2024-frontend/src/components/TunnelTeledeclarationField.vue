<script setup>
import { ref, computed, onMounted } from "vue"
import { storeToRefs } from "pinia"
import { useRoute } from "vue-router"
import { useStoreTeledeclaration } from "@/stores/teledeclaration"
import { useStorePurchaseSummary } from "@/stores/purchaseSummary"
import IconLink from "@/components/IconLink.vue"
import AppSeparator from "@/components/AppSeparator.vue"
import AppTooltipHover from "@/components/AppTooltipHover.vue"
import AppBadgeFieldOptional from "@/components/AppBadgeFieldOptional.vue"
import TunnelTeledeclarationAutofill from "@/components/TunnelTeledeclarationAutofill.vue"
import tunnelTeledeclarationService from "@/services/tunnelTeledeclaration"

/* Stores */
const props = defineProps(["name"])
const emit = defineEmits(["change"])
const storeTeledeclaration = useStoreTeledeclaration()
const storePurchaseSummary = useStorePurchaseSummary()
const { purchaseSummary, hasPurchaseTotal } = storeToRefs(storePurchaseSummary)
const route = useRoute()

/* Informations */
const field = ref()
const data = computed(() => tunnelTeledeclarationService.getField(props.name))
const isNumber = computed(() => data.value?.type === "number")
const isText = computed(() => data.value?.type === "text")
const isTextarea = computed(() => data.value?.type === "textarea")
const isSelect = computed(() => data.value?.type === "select")
const isCheckboxes = computed(() => data.value?.type === "checkboxes")
const isRadio = computed(() => data.value?.type === "radio")
const diagnosticType = computed(() => storeTeledeclaration.diagnostic?.diagnosticType)
const isRequired = computed(() => data.value.requiredByType ? data.value.requiredByType[diagnosticType.value] : data.value.required)
const label = computed(() => data.value.shortName)
const tooltip = computed(() => data.value.tooltip)
const isRelatedVertical = computed(() => data.value?.isRelatedField === "vertical")
const isRelatedHorizontal = computed(() => data.value?.isRelatedField === "horizontal")
const placeholder = computed(() => isRequired.value ? undefined : "Je ne sais pas")
const errorMessage = computed(() => tunnelTeledeclarationService.getFieldError(props.name, storeTeledeclaration.getDisplayedErrors(route.meta)))
const selectErrorMessage = computed(() => errorMessage.value?.join(". "))
const hint = computed(() => data.value.hint)
const hasOptionNonConcerne = computed(() => data.value?.isRequiredDependsOnCanteen && (isRadio.value || isCheckboxes.value))
const optionNonConcerne = { label: "Non concerné", value: "" }
const options = computed(() => hasOptionNonConcerne.value ? [...data.value.options, optionNonConcerne] : data.value.options)
const radioOptions = computed(() => options.value.map((option) => ({ label: option.label, value: option.value })))
const isInline = computed(() => data.value?.inline)
const checkboxesOptions = computed(() => options.value.map((option) => ({ id: `${props.name}-${option.value}`, name: props.name, label: option.label, value: option.value })))

/* Non concerné : an empty value is saved as null, select the option only if the page has already been visited */
const isNonConcerne = computed(() => {
  const isEmpty = field.value === null || field.value === undefined
  return hasOptionNonConcerne.value && isEmpty && storeTeledeclaration.isPageVisited(route.meta)
})

/* OSA */
const isAutofill = computed(() => data.value?.autofill === true)
const displayAutofill = computed(() => hasPurchaseTotal.value && isAutofill.value)
const valueBeforeAutofill = ref()

/* Actions */
const cleanValue = (value) => {
  if (value === "") return null
  if (value < 0) return 0
  return value
}

const fieldChange = () =>  {
  field.value = cleanValue(field.value)
  storeTeledeclaration.setValue(props.name, field.value)
  emit("change", field.value)
}

const preventScrollChange = (event) => event.target.blur()

const clearFieldError = () => storeTeledeclaration.clearError(props.name)

const prefillField = () => {
  field.value = storeTeledeclaration.diagnostic[props.name]
  if (isCheckboxes.value && !field.value) field.value = []
  if (isNonConcerne.value) field.value = ""
  valueBeforeAutofill.value = field.value
}
onMounted(prefillField)

/* Autofill */
const fillField = (amount) => {
  valueBeforeAutofill.value = field.value
  field.value = amount
  fieldChange()
}
const resetField = () => {
  const previousEqualsAutofill = Number(valueBeforeAutofill.value) === purchaseSummary.value?.[props.name]
  const emptyValue = isRequired.value ? 0 : null
  field.value = previousEqualsAutofill ? emptyValue : valueBeforeAutofill.value
  fieldChange()
}
</script>
<template>
  <div class="fr-grid-row fr-col-12">
    <IconLink v-if="isRelatedVertical" class="fr-col-1" bottom="1.25rem" />
    <div v-if="isRelatedHorizontal" class="fr-col-2 fr-pr-3w ma-cantine--flex-start">
      <AppSeparator class="fr-m-0" />
    </div>
    <div class="fr-col" :class="{'fr-pt-1w': isRelatedVertical}">
      <DsfrInputGroup v-if="isNumber" :error-message="errorMessage" :wrapper-class="{ 'tunnel-teledeclaration-field__autofill-group': displayAutofill }">
        <template #before-input>
          <TunnelTeledeclarationAutofill v-if="displayAutofill" :name="props.name" :value="field" @fill="fillField" @reset="resetField" class="tunnel-teledeclaration-field__container-tag" />
        </template>
        <template #default="{ isInvalid, descriptionId }">
          <DsfrInput v-model="field" :label="label" :label-visible="true" :name="props.name" type="number" @change="fieldChange" @update:modelValue="clearFieldError" @wheel="preventScrollChange" :is-invalid="isInvalid" :description-id="descriptionId" :hint="hint" :placeholder="placeholder" min="0">
            <template #required-tip><AppBadgeFieldOptional v-if="!isRequired" /></template>
          </DsfrInput>
        </template>
      </DsfrInputGroup>
      <DsfrInputGroup v-if="isText" :error-message="errorMessage">
        <template #default="{ isInvalid, descriptionId }">
          <DsfrInput v-model="field" :label="label" :label-visible="true" :name="props.name" type="text" @change="fieldChange" @update:modelValue="clearFieldError" :is-invalid="isInvalid" :description-id="descriptionId" :hint="hint">
            <template #required-tip><AppBadgeFieldOptional v-if="!isRequired" /></template>
          </DsfrInput>
        </template>
      </DsfrInputGroup>
      <DsfrInputGroup v-if="isTextarea" :error-message="errorMessage">
        <template #default="{ isInvalid, descriptionId }">
          <DsfrInput v-model="field" :label="label" :label-visible="true" :name="props.name" is-textarea rows="4" class="ma-cantine--textarea" @change="fieldChange" @update:modelValue="clearFieldError" :is-invalid="isInvalid" :description-id="descriptionId" :hint="hint">
            <template #required-tip><AppBadgeFieldOptional v-if="!isRequired" /></template>
          </DsfrInput>
        </template>
      </DsfrInputGroup>
      <DsfrSelect v-if="isSelect" v-model="field" :label="label" :label-visible="true" :name="props.name" :options="options" @update:modelValue="fieldChange" :error-message="selectErrorMessage" :hint="hint">
        <template #required-tip><AppBadgeFieldOptional v-if="!isRequired" /></template>
      </DsfrSelect>
      <DsfrRadioButtonSet v-if="isRadio" v-model="field" :legend="label" :name="props.name" :options="radioOptions" :inline="isInline" @update:modelValue="fieldChange" :error-message="selectErrorMessage" :hint="hint">
        <template #required-tip><AppBadgeFieldOptional v-if="!isRequired" /></template>
      </DsfrRadioButtonSet>
      <DsfrCheckboxSet v-if="isCheckboxes" v-model="field" :legend="label" :options="checkboxesOptions" :inline="isInline" @update:modelValue="fieldChange" :error-message="selectErrorMessage">
        <template #required-tip><AppBadgeFieldOptional v-if="!isRequired" /></template>
      </DsfrCheckboxSet>
    </div>
    <div v-if="tooltip" class="tunnel-teledeclaration-field__tooltip fr-pl-1w fr-pb-1v" :class="{ 'tunnel-teledeclaration-field__tooltip--bottom': isNumber || isText }">
      <AppTooltipHover :content="tooltip" />
    </div>
  </div>
</template>

<style scoped lang="scss">
.tunnel-teledeclaration-field {

  &__tooltip {
    align-self: flex-start;

    &--bottom {
      align-self: flex-end;
    }
  }

  &__autofill-group {
    display: grid;
    grid-template-columns: 1fr auto;
    grid-template-areas:
      "label label"
      "input osa"
      "messages messages";

    :deep(.fr-label) {
      grid-area: label;
    }

    :deep(input.fr-input) {
      grid-area: input;
      border-top-right-radius: 0;
    }

    :deep(.fr-messages-group) {
      grid-area: messages;
    }
  }

  &__container-tag {
    grid-area: osa;
  }
}
</style>
