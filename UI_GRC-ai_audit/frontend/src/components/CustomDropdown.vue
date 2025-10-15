<template>
  <div class="dropdown-container">
    <button class="filter-btn" @click="toggleDropdown">
      <PhCalendar v-if="showCalendarIcon" :size="16" />
      <span class="text-content">
        <span class="dropdown-label">{{ config.label || config.name }}: </span>
        <span class="dropdown-value">{{ selectedLabel }}</span>
      </span>
      <PhCaretDown :size="16" />
    </button>
    <div v-if="isOpen" class="dropdown-menu">
      <input
        v-if="showSearchBar"
        v-model="searchQuery"
        type="text"
        class="dropdown-search"
        placeholder="Search..."
        @click.stop
      />
      <div 
        v-for="option in filteredOptions" 
        :key="option.value"
        class="dropdown-item"
        @click="selectOption(option)"
      >
        {{ option.label }}
      </div>
      <div v-if="filteredOptions.length === 0" class="dropdown-no-results">
        No results found
      </div>
    </div>
  </div>
</template>

<script>
import { PhCalendar, PhCaretDown } from '@phosphor-icons/vue';

export default {
  name: 'CustomDropdown',
  components: {
    PhCalendar,
    PhCaretDown
  },
  props: {
    config: {
      type: Object,
      required: true
    },
    modelValue: {
      type: String,
      default: ''
    },
    showSearchBar: {
      type: Boolean,
      default: true
    }
  },
  data() {
    return {
      isOpen: false,
      searchQuery: ''
    }
  },
  computed: {
    selectedLabel() {
      const options = this.config.values || this.config.options || [];
      const selectedOption = options.find(option => option.value === this.modelValue);
      if (selectedOption) {
        return selectedOption.label;
      }
      return this.config.defaultValue || this.config.defaultLabel || 'Select...';
    },
    showCalendarIcon() {
      return (this.config.label || this.config.name) === 'Due Date';
    },
    filteredOptions() {
      const options = this.config.values || this.config.options || [];
      if (!this.searchQuery) return options;
      const query = this.searchQuery.toLowerCase();
      return options.filter(option =>
        option.label && option.label.toLowerCase().includes(query)
      );
    }
  },
  mounted() {
    // Add event listener for clicking outside
    document.addEventListener('click', this.closeDropdown);
  },
  // eslint-disable-next-line vue/no-deprecated-destroyed-lifecycle
  beforeDestroy() {
    // Remove event listener
    document.removeEventListener('click', this.closeDropdown);
  },
  methods: {
    toggleDropdown() {
      this.isOpen = !this.isOpen;
      if (this.isOpen) {
        this.searchQuery = '';
      }
    },
    selectOption(option) {
      this.$emit('update:modelValue', option.value);
      this.$emit('change', option);
      this.isOpen = false;
    },
    // Close dropdown when clicking outside
    closeDropdown(event) {
      if (!event.target.closest('.dropdown-container')) {
        this.isOpen = false;
      }
    }
  }
}
</script>

<style scoped>
.dropdown-container {
  position: relative !important;
  display: inline-block !important;
  z-index: 100 !important;
  font-family: var(--font-family, inherit) !important;
}

.filter-btn {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 10px 16px;
  background: var(--dropdown-bg, white);
  border: 1px solid var(--dropdown-border, #ddd);
  border-radius: 8px;
  cursor: pointer;
  font-size: 14px;
  color: var(--dropdown-label-text, #333);
  transition: all 0.3s;
  width: 100%;
  min-width: 250px;
  height: 45px;
  justify-content: space-between;
  font-family: var(--font-family, inherit);
}

.filter-btn:hover {
  background: var(--dropdown-hover-bg, #f8f9fa);
  border-color: var(--dropdown-hover-border, #7B6FDD);
  box-shadow: 0 0 0 2px rgba(123, 111, 221, 0.1);
}

.text-content {
  display: flex;
  align-items: center;
  gap: 0.25rem;
  flex: 1;
  font-family: var(--font-family, inherit);
}

.dropdown-label {
  color: var(--dropdown-label-text, #333);
  font-weight: 500;
  font-family: var(--font-family, inherit);
}

.dropdown-value {
  font-weight: 500;
  color: var(--dropdown-value-text, #7B6FDD);
  font-family: var(--font-family, inherit);
}

.dropdown-menu {
  position: absolute !important;
  top: 100% !important;
  left: 0 !important;
  right: 0 !important;
  background: var(--dropdown-menu-bg, white) !important;
  border: 1px solid var(--dropdown-border, #ddd) !important;
  border-radius: 8px !important;
  box-shadow: 0 4px 6px -1px var(--dropdown-menu-shadow, rgba(0, 0, 0, 0.1)) !important;
  z-index: 99999 !important;
  margin-top: 4px !important;
  width: 100% !important;
  min-width: 250px !important;
  max-width: 400px !important;
  font-family: var(--font-family, inherit) !important;
  max-height: 300px !important; /* Optimized height to prevent overflow */
  overflow-y: auto !important;
  overflow-x: hidden !important; /* Prevent horizontal scrolling */
  padding-top: 0 !important;
  /* Enhanced scrollbar styling for better UX */
  scrollbar-width: thin !important;
  scrollbar-color: #7B6FDD #f1f1f1 !important;
}

.dropdown-search {
  width: 100%;
  box-sizing: border-box;
  padding: 20px 12px;
  border: none;
  border-bottom: 1px solid var(--dropdown-border, #ddd);
  outline: none;
  font-size: 14px;
  border-radius: 8px 8px 0 0;
  margin-bottom: 4px;
  font-family: var(--font-family, inherit);
}

.dropdown-item {
  padding: 10px 16px;
  cursor: pointer;
  font-size: 14px;
  color: var(--dropdown-item-text, #333);
  transition: background-color 0.2s;
  font-family: var(--font-family, inherit);
  word-wrap: break-word;
  overflow-wrap: break-word;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
  max-width: 100%;
}

.dropdown-item:hover {
  background: var(--dropdown-item-hover-bg, #f8f9fa);
}

.dropdown-item:first-child {
  border-radius: 8px 8px 0 0;
}

.dropdown-item:last-child {
  border-radius: 0 0 8px 8px;
}

.dropdown-no-results {
  padding: 10px 16px;
  color: #999;
  font-size: 14px;
  text-align: center;
}

/* Webkit scrollbar styling for better cross-browser support */
.dropdown-menu::-webkit-scrollbar {
  width: 6px !important;
}

.dropdown-menu::-webkit-scrollbar-track {
  background: #f1f1f1 !important;
  border-radius: 3px !important;
}

.dropdown-menu::-webkit-scrollbar-thumb {
  background: #7B6FDD !important;
  border-radius: 3px !important;
  transition: background 0.3s ease !important;
}

.dropdown-menu::-webkit-scrollbar-thumb:hover {
  background: #6B5FCD !important;
}


</style> 