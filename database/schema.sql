-- ============================================================
-- Multi-Dimensional Writing Assessment System
-- Database Schema for MySQL 8.0+
-- ============================================================

CREATE DATABASE IF NOT EXISTS writing_assessment
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

USE writing_assessment;

-- 1. Users table
CREATE TABLE IF NOT EXISTS users (
    id VARCHAR(36) PRIMARY KEY,
    email VARCHAR(255) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    full_name VARCHAR(255) NOT NULL,
    role ENUM('learner', 'teacher', 'admin') NOT NULL DEFAULT 'learner',
    is_active BOOLEAN NOT NULL DEFAULT TRUE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP NOT NULL,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP NOT NULL,
    INDEX idx_users_email (email)
) ENGINE=InnoDB;

-- 2. Learner metadata (for O3 fairness analysis)
CREATE TABLE IF NOT EXISTS learner_metadata (
    id VARCHAR(36) PRIMARY KEY,
    user_id VARCHAR(36) NOT NULL UNIQUE,
    first_language VARCHAR(100) NULL,
    proficiency_level VARCHAR(50) NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP NOT NULL,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    INDEX idx_learner_metadata_l1 (first_language)
) ENGINE=InnoDB;

-- 3. Essays table
CREATE TABLE IF NOT EXISTS essays (
    id VARCHAR(36) PRIMARY KEY,
    user_id VARCHAR(36) NOT NULL,
    title VARCHAR(500) NULL,
    content MEDIUMTEXT NOT NULL,
    word_count INT NOT NULL DEFAULT 0,
    status ENUM('submitted', 'processing', 'assessed', 'error') NOT NULL DEFAULT 'submitted',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP NOT NULL,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    INDEX idx_essays_user_id (user_id),
    INDEX idx_essays_status (status)
) ENGINE=InnoDB;

-- 4. Model versions (for O2 reproducibility)
CREATE TABLE IF NOT EXISTS model_versions (
    id VARCHAR(36) PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    version VARCHAR(50) NOT NULL,
    architecture VARCHAR(255) NOT NULL,
    config JSON NULL,
    dataset_version VARCHAR(255) NULL,
    checkpoint_path VARCHAR(500) NULL,
    description TEXT NULL,
    status ENUM('training', 'trained', 'validated', 'deployed', 'retired') NOT NULL DEFAULT 'training',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP NOT NULL,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP NOT NULL
) ENGINE=InnoDB;

-- 5. Assessments table
CREATE TABLE IF NOT EXISTS assessments (
    id VARCHAR(36) PRIMARY KEY,
    essay_id VARCHAR(36) NOT NULL,
    user_id VARCHAR(36) NOT NULL,
    model_version_id VARCHAR(36) NULL,
    status ENUM('pending', 'processing', 'completed', 'failed') NOT NULL DEFAULT 'pending',
    latency_ms DOUBLE NULL,
    is_prototype BOOLEAN NOT NULL DEFAULT TRUE,
    error_message VARCHAR(1000) NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP NOT NULL,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP NOT NULL,
    FOREIGN KEY (essay_id) REFERENCES essays(id) ON DELETE CASCADE,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (model_version_id) REFERENCES model_versions(id) ON DELETE SET NULL,
    INDEX idx_assessments_essay (essay_id),
    INDEX idx_assessments_user (user_id)
) ENGINE=InnoDB;

-- 6. Dimension scores (Multidimensional predictions)
CREATE TABLE IF NOT EXISTS dimension_scores (
    id VARCHAR(36) PRIMARY KEY,
    assessment_id VARCHAR(36) NOT NULL,
    dimension_name VARCHAR(100) NOT NULL,
    predicted_score DOUBLE NOT NULL,
    confidence DOUBLE NULL,
    min_score DOUBLE NOT NULL DEFAULT 0.0,
    max_score DOUBLE NOT NULL DEFAULT 10.0,
    is_valid BOOLEAN NOT NULL DEFAULT TRUE,
    validation_notes TEXT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP NOT NULL,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP NOT NULL,
    FOREIGN KEY (assessment_id) REFERENCES assessments(id) ON DELETE CASCADE,
    INDEX idx_dim_scores_assessment (assessment_id),
    INDEX idx_dim_scores_name (dimension_name)
) ENGINE=InnoDB;

-- 7. Feedback items (O4 dimension-specific actionable recommendations)
CREATE TABLE IF NOT EXISTS feedback_items (
    id VARCHAR(36) PRIMARY KEY,
    assessment_id VARCHAR(36) NOT NULL,
    dimension_name VARCHAR(100) NOT NULL,
    category VARCHAR(50) NOT NULL,
    issue TEXT NOT NULL,
    explanation TEXT NOT NULL,
    recommendation TEXT NOT NULL,
    priority INT NOT NULL DEFAULT 0,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP NOT NULL,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP NOT NULL,
    FOREIGN KEY (assessment_id) REFERENCES assessments(id) ON DELETE CASCADE,
    INDEX idx_feedback_assessment (assessment_id),
    INDEX idx_feedback_dimension (dimension_name)
) ENGINE=InnoDB;

-- 8. Expert ratings (for O2 validation)
CREATE TABLE IF NOT EXISTS expert_ratings (
    id VARCHAR(36) PRIMARY KEY,
    essay_id VARCHAR(36) NOT NULL,
    dimension_name VARCHAR(100) NOT NULL,
    score DOUBLE NOT NULL,
    rater_id VARCHAR(100) NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP NOT NULL,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP NOT NULL,
    FOREIGN KEY (essay_id) REFERENCES essays(id) ON DELETE CASCADE,
    INDEX idx_expert_ratings_essay (essay_id),
    INDEX idx_expert_ratings_dim (dimension_name)
) ENGINE=InnoDB;

-- 9. Experiments (for O2 reproducibility)
CREATE TABLE IF NOT EXISTS experiments (
    id VARCHAR(36) PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    description TEXT NULL,
    model_version_id VARCHAR(36) NULL,
    config JSON NULL,
    seed INT NOT NULL DEFAULT 42,
    status ENUM('created', 'running', 'completed', 'failed') NOT NULL DEFAULT 'created',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP NOT NULL,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP NOT NULL,
    FOREIGN KEY (model_version_id) REFERENCES model_versions(id) ON DELETE SET NULL
) ENGINE=InnoDB;

-- 10. Evaluation runs (for O2 split metrics)
CREATE TABLE IF NOT EXISTS evaluation_runs (
    id VARCHAR(36) PRIMARY KEY,
    experiment_id VARCHAR(36) NOT NULL,
    split VARCHAR(20) NOT NULL,
    metrics JSON NULL,
    status ENUM('running', 'completed', 'failed') NOT NULL DEFAULT 'running',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP NOT NULL,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP NOT NULL,
    FOREIGN KEY (experiment_id) REFERENCES experiments(id) ON DELETE CASCADE,
    INDEX idx_eval_runs_exp (experiment_id)
) ENGINE=InnoDB;

-- 11. Fairness results (for O3 group disparity analysis)
CREATE TABLE IF NOT EXISTS fairness_results (
    id VARCHAR(36) PRIMARY KEY,
    evaluation_run_id VARCHAR(36) NOT NULL,
    dimension_name VARCHAR(100) NOT NULL,
    group_attribute VARCHAR(100) NOT NULL,
    group_value VARCHAR(100) NOT NULL,
    sample_count INT NOT NULL,
    mae DOUBLE NOT NULL,
    rmse DOUBLE NOT NULL,
    error_distribution JSON NULL,
    ci_lower DOUBLE NULL,
    ci_upper DOUBLE NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP NOT NULL,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP NOT NULL,
    FOREIGN KEY (evaluation_run_id) REFERENCES evaluation_runs(id) ON DELETE CASCADE,
    INDEX idx_fairness_eval_run (evaluation_run_id)
) ENGINE=InnoDB;

-- 12. Calibration results
CREATE TABLE IF NOT EXISTS calibration_results (
    id VARCHAR(36) PRIMARY KEY,
    evaluation_run_id VARCHAR(36) NOT NULL,
    dimension_name VARCHAR(100) NOT NULL,
    calibration_error DOUBLE NOT NULL,
    reliability_data JSON NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP NOT NULL,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP NOT NULL,
    FOREIGN KEY (evaluation_run_id) REFERENCES evaluation_runs(id) ON DELETE CASCADE
) ENGINE=InnoDB;

-- 13. System events (audit log)
CREATE TABLE IF NOT EXISTS system_events (
    id VARCHAR(36) PRIMARY KEY,
    event_type VARCHAR(100) NOT NULL,
    severity ENUM('info', 'warning', 'error', 'critical') NOT NULL DEFAULT 'info',
    details JSON NULL,
    user_id VARCHAR(36) NULL,
    ip_address VARCHAR(45) NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP NOT NULL,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP NOT NULL,
    INDEX idx_system_events_type (event_type),
    INDEX idx_system_events_severity (severity)
) ENGINE=InnoDB;
