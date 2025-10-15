import AIRecommendationPanel from '@/components/AIRecommendationPanel.vue';

export default {
  components: {
    AIRecommendationPanel
  },
  data() {
    return {
      showAIRecommendations: false,
      aiTaskData: null
    };
  },
  methods: {
    openAIRecommendations() {
      // Prepare task data based on form type
      this.aiTaskData = this.prepareAITaskData();
      this.showAIRecommendations = true;
    },
    
    prepareAITaskData() {
      // Override this method in each form component
      return {
        title: this.formData.title || this.formData.auditTitle || '',
        description: this.formData.description || this.formData.auditDescription || '',
        domain: this.formData.domain || 'General',
        severity: this.formData.severity || 'Medium',
        departmentId: this.formData.departmentId || 1
      };
    },
    
    onAuditorSelected(auditor) {
      // Handle auditor selection
      if (this.formData.auditorId !== undefined) {
        this.formData.auditorId = auditor.user_id;
      }
      if (this.formData.auditorName !== undefined) {
        this.formData.auditorName = auditor.user_name;
      }
      this.$emit('auditor-selected', auditor);
    },
    
    onReviewerSelected(reviewer) {
      // Handle reviewer selection
      if (this.formData.reviewerId !== undefined) {
        this.formData.reviewerId = reviewer.user_id;
      }
      if (this.formData.reviewerName !== undefined) {
        this.formData.reviewerName = reviewer.user_name;
      }
      this.$emit('reviewer-selected', reviewer);
    },
    
    onAIRecommendationsClose() {
      this.showAIRecommendations = false;
    }
  }
};
