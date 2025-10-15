# Generated manually for AuditDocument and AuditDocumentMapping models

from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    dependencies = [
        ('grc', '0009_auto_20250911_1231'),
    ]

    operations = [
        migrations.CreateModel(
            name='AuditDocument',
            fields=[
                ('DocumentId', models.AutoField(primary_key=True, serialize=False)),
                ('DocumentName', models.CharField(max_length=255)),
                ('DocumentType', models.CharField(choices=[('evidence', 'Evidence'), ('policy_doc', 'Policy Document'), ('compliance_doc', 'Compliance Document'), ('audit_doc', 'Audit Document'), ('other', 'Other')], default='evidence', max_length=50)),
                ('FilePath', models.CharField(max_length=500)),
                ('FileSize', models.BigIntegerField()),
                ('FileExtension', models.CharField(max_length=10)),
                ('MimeType', models.CharField(max_length=100)),
                ('UploadedDate', models.DateTimeField(auto_now_add=True)),
                ('UploadStatus', models.CharField(choices=[('uploading', 'Uploading'), ('uploaded', 'Uploaded'), ('processing', 'Processing'), ('processed', 'Processed'), ('failed', 'Failed')], default='uploading', max_length=20)),
                ('ProcessingStatus', models.CharField(choices=[('pending', 'Pending'), ('processing', 'Processing'), ('completed', 'Completed'), ('failed', 'Failed')], default='pending', max_length=20)),
                ('ProcessingResults', models.JSONField(blank=True, null=True)),
                ('ExternalSource', models.CharField(choices=[('manual', 'Manual Upload'), ('jira', 'Jira Integration'), ('log360', 'Log 360 Integration'), ('teams', 'Microsoft Teams Integration'), ('api', 'API Integration')], default='manual', max_length=20)),
                ('ExternalId', models.CharField(blank=True, max_length=100, null=True)),
                ('AuditId', models.ForeignKey(db_column='AuditId', on_delete=django.db.models.deletion.CASCADE, related_name='documents', to='grc.audit')),
                ('ComplianceId', models.ForeignKey(blank=True, db_column='ComplianceId', null=True, on_delete=django.db.models.deletion.CASCADE, to='grc.compliance')),
                ('PolicyId', models.ForeignKey(blank=True, db_column='PolicyId', null=True, on_delete=django.db.models.deletion.CASCADE, to='grc.policy')),
                ('SubPolicyId', models.ForeignKey(blank=True, db_column='SubPolicyId', null=True, on_delete=django.db.models.deletion.CASCADE, to='grc.subpolicy')),
                ('UploadedBy', models.ForeignKey(db_column='UploadedBy', on_delete=django.db.models.deletion.CASCADE, to='grc.users')),
            ],
            options={
                'db_table': 'grc_auditdocument',
            },
        ),
        migrations.CreateModel(
            name='AuditDocumentMapping',
            fields=[
                ('MappingId', models.AutoField(primary_key=True, serialize=False)),
                ('ComplianceRequirement', models.CharField(max_length=500)),
                ('MappingConfidence', models.FloatField()),
                ('MappingStatus', models.CharField(choices=[('pending', 'Pending'), ('mapped', 'Mapped'), ('reviewed', 'Reviewed'), ('approved', 'Approved'), ('rejected', 'Rejected')], default='pending', max_length=20)),
                ('MappedDate', models.DateTimeField(auto_now_add=True)),
                ('ReviewedDate', models.DateTimeField(blank=True, null=True)),
                ('ReviewerComments', models.TextField(blank=True, null=True)),
                ('ComplianceStatus', models.CharField(choices=[('compliant', 'Compliant'), ('non_compliant', 'Non-Compliant'), ('partially_compliant', 'Partially Compliant'), ('not_applicable', 'Not Applicable')], max_length=20)),
                ('DocumentId', models.ForeignKey(db_column='DocumentId', on_delete=django.db.models.deletion.CASCADE, related_name='mappings', to='grc.auditdocument')),
                ('ReviewedBy', models.ForeignKey(blank=True, db_column='ReviewedBy', null=True, on_delete=django.db.models.deletion.CASCADE, to='grc.users')),
            ],
            options={
                'db_table': 'grc_auditdocumentmapping',
            },
        ),
    ]
