# ML Training Documentation for AI Recommendation System

## Overview
The AI recommendation system uses Machine Learning models trained on historical audit data to predict the best auditor and reviewer assignments.

## Database Tables and Columns Used

### Primary Training Data Source
**Table: `audit`** - Main audit records table

#### Core Audit Columns:
- `AuditId` - Unique audit identifier
- `Title` - Audit title/name
- `Scope` - Audit scope description
- `Objective` - Audit objective
- `BusinessUnit` - Business unit being audited
- `AuditType` - Type of audit ('R' for Regular, 'A' for AI)
- `Status` - Current audit status
- `ReviewStatus` - Review approval status
- `CompletionDate` - When audit was completed
- `AssignedDate` - When audit was assigned
- `Auditor` - User ID of assigned auditor
- `Reviewer` - User ID of assigned reviewer
- `Assignee` - User ID of assignee

#### Related Tables (JOINed):
- `frameworks` - Framework information
  - `FrameworkName` - Name of compliance framework
- `policies` - Policy information
  - `PolicyName` - Name of policy
- `subpolicies` - Sub-policy information
  - `SubPolicyName` - Name of sub-policy
- `users` - User information
  - `UserName` - User's name
  - `DepartmentId` - User's department

#### Calculated Fields:
- `success_score` - Binary success indicator (1 if completed AND approved, 0 otherwise)
- `completion_days` - Days between assignment and completion

## Machine Learning Models

### 1. Auditor Recommendation Model
**Algorithm**: Gradient Boosting Regressor
**Purpose**: Predict success probability for auditor assignments

#### Features (10 features):
1. **Content Length** - Length of combined text (Title + Scope + Objective + Framework + BusinessUnit)
2. **Total Audits** - User's total number of assigned audits
3. **Completed Audits** - User's number of completed audits
4. **Approved Audits** - User's number of approved audits
5. **Avg Completion Days** - User's average time to complete audits
6. **Frameworks Worked** - Number of different frameworks user has worked with
7. **Business Units Worked** - Number of different business units user has worked with
8. **Skills Count** - Number of skills extracted from user's audit history
9. **AI Audit Flag** - Binary flag (1 if AI audit, 0 if regular)
10. **Completion Status** - Binary flag (1 if completed, 0 otherwise)

#### Target Variable:
- **Success Score** (0-1): 
  - Base: 1 if audit completed AND review approved, 0 otherwise
  - Adjusted by time factor: `success_score * max(0, 1 - (completion_days / 30))`

### 2. Reviewer Recommendation Model
**Algorithm**: Gradient Boosting Regressor
**Purpose**: Predict success probability for reviewer assignments

#### Features (10 features):
1. **Content Length** - Length of combined text (Title + Scope + Objective + Framework + BusinessUnit)
2. **Total Audits** - User's total number of assigned audits
3. **Completed Audits** - User's number of completed audits
4. **Approved Audits** - User's number of approved audits
5. **Avg Completion Days** - User's average time to complete audits
6. **Frameworks Worked** - Number of different frameworks user has worked with
7. **Business Units Worked** - Number of different business units user has worked with
8. **Skills Count** - Number of skills extracted from user's audit history
9. **AI Audit Flag** - Binary flag (1 if AI audit, 0 if regular)
10. **Review Approval Flag** - Binary flag (1 if review approved, 0 otherwise)

#### Target Variable:
- **Review Success Score** (0-1):
  - Base: 1 if review approved, 0 otherwise
  - Adjusted by time factor: `review_score * max(0, 1 - (completion_days / 14))`

## Feature Engineering

### User Performance Metrics
For each user, the system calculates:
- **Total Audits**: Count of all audits assigned to user
- **Completed Audits**: Count of audits with Status = 'Completed'
- **Approved Audits**: Count of audits with ReviewStatus = 'Approved'
- **Average Completion Days**: Mean time from assignment to completion
- **Frameworks Worked**: Count of distinct frameworks user has worked with
- **Business Units Worked**: Count of distinct business units user has worked with

### Skills Extraction
Skills are extracted from user's completed audit history:
- Framework names from `frameworks.FrameworkName`
- Policy names from `policies.PolicyName`
- Business units from `audit.BusinessUnit`

### Text Processing
- Combines Title, Scope, Objective, FrameworkName, and BusinessUnit
- Uses length as a feature (longer content = more complex audit)

## Model Training Process

### Data Preparation
1. **Query Training Data**: Fetches up to 1000 most recent audit records
2. **Filter by Role**: Separates auditor and reviewer assignments
3. **Calculate Features**: Computes 10 features for each user-audit combination
4. **Create Targets**: Calculates success scores with time adjustments

### Training Configuration
- **Algorithm**: GradientBoostingRegressor
- **Parameters**:
  - `n_estimators=100`
  - `learning_rate=0.1`
  - `max_depth=6`
  - `random_state=42`
- **Data Split**: 80% training, 20% testing
- **Evaluation Metrics**: R² score, Mean Squared Error

### Model Persistence
- Models saved as `.pkl` files in `ai_services/auditor_assignment/models/`
- `auditor_model.pkl` - Trained auditor recommendation model
- `reviewer_model.pkl` - Trained reviewer recommendation model

## Prediction Process

### For New Recommendations
1. **Get All Users**: Fetch active users from database
2. **Create Feature Vector**: For each user, create 10-feature vector
3. **Predict Success Score**: Use trained model to predict success probability
4. **Rank Users**: Sort by predicted success score (0-1)
5. **Return Top N**: Return top recommendations with confidence scores

### Feature Vector for Predictions
Same 10 features as training, but calculated for the specific audit task:
- Content length of the new audit
- User's historical performance metrics
- User's skills and experience
- Audit type and complexity indicators

## Training Data Statistics

### Current Dataset (from test results):
- **Total Training Samples**: 144 audit records
- **Model Accuracy**: 85%
- **Data Source**: Historical audit assignments from database
- **Time Range**: Most recent 1000 audit records

### Data Quality Features:
- **Success Rate Calculation**: Based on completion + approval
- **Time Penalty**: Adjusts scores for slow completion
- **Skill Matching**: Extracts skills from actual audit history
- **Experience Weighting**: Considers user's audit experience

## Usage

### Training the Models
```bash
python train_ai_models.py
```

### API Endpoints
- `POST /api/train-ai-models/` - Train ML models
- `GET /api/ai-system-status/` - Check training status
- `POST /api/ai-recommendations/` - Get ML-based recommendations

### Model Files
- `ai_services/auditor_assignment/models/auditor_model.pkl`
- `ai_services/auditor_assignment/models/reviewer_model.pkl`

## Performance Metrics

### Model Evaluation
- **R² Score**: Measures how well the model explains variance
- **MSE**: Mean Squared Error for regression accuracy
- **Training Samples**: Number of records used for training
- **Model Accuracy**: Overall prediction accuracy

### Recommendation Quality
- **ML Prediction**: Raw model output (0-1)
- **Experience Match**: Normalized audit count
- **Skills Match**: Normalized skills count
- **Domain Expertise**: Normalized framework experience
- **Availability**: Assumed availability score

This ML system provides intelligent, data-driven recommendations based on actual historical performance rather than random or rule-based approaches.
