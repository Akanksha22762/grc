-- Create AuditDocument table
CREATE TABLE IF NOT EXISTS grc_auditdocument (
    DocumentId INT AUTO_INCREMENT PRIMARY KEY,
    AuditId INT NOT NULL,
    PolicyId INT NULL,
    SubPolicyId INT NULL,
    ComplianceId INT NULL,
    DocumentName VARCHAR(255) NOT NULL,
    DocumentType VARCHAR(50) DEFAULT 'evidence',
    FilePath VARCHAR(500) NOT NULL,
    FileSize BIGINT NOT NULL,
    FileExtension VARCHAR(10) NOT NULL,
    MimeType VARCHAR(100) NOT NULL,
    UploadedBy INT NOT NULL,
    UploadedDate DATETIME DEFAULT CURRENT_TIMESTAMP,
    UploadStatus VARCHAR(20) DEFAULT 'uploading',
    ProcessingStatus VARCHAR(20) DEFAULT 'pending',
    ProcessingResults JSON NULL,
    ExternalSource VARCHAR(20) DEFAULT 'manual',
    ExternalId VARCHAR(100) NULL,
    FOREIGN KEY (AuditId) REFERENCES grc_audit(AuditId) ON DELETE CASCADE,
    FOREIGN KEY (PolicyId) REFERENCES grc_policy(PolicyId) ON DELETE CASCADE,
    FOREIGN KEY (SubPolicyId) REFERENCES grc_subpolicy(SubPolicyId) ON DELETE CASCADE,
    FOREIGN KEY (ComplianceId) REFERENCES grc_compliance(ComplianceId) ON DELETE CASCADE,
    FOREIGN KEY (UploadedBy) REFERENCES grc_users(UserId) ON DELETE CASCADE
);

-- Create AuditDocumentMapping table
CREATE TABLE IF NOT EXISTS grc_auditdocumentmapping (
    MappingId INT AUTO_INCREMENT PRIMARY KEY,
    DocumentId INT NOT NULL,
    ComplianceRequirement VARCHAR(500) NOT NULL,
    MappingConfidence FLOAT NOT NULL,
    MappingStatus VARCHAR(20) DEFAULT 'pending',
    MappedDate DATETIME DEFAULT CURRENT_TIMESTAMP,
    ReviewedDate DATETIME NULL,
    ReviewerComments TEXT NULL,
    ComplianceStatus VARCHAR(20) NULL,
    ReviewedBy INT NULL,
    FOREIGN KEY (DocumentId) REFERENCES grc_auditdocument(DocumentId) ON DELETE CASCADE,
    FOREIGN KEY (ReviewedBy) REFERENCES grc_users(UserId) ON DELETE CASCADE
);
