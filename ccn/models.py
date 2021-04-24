# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models



class Agents(models.Model):
    group_code = models.CharField(db_column='Group_Code', max_length=15, blank=True, null=True)  # Field name made lowercase.
    agent_code = models.CharField(db_column='Agent_Code', max_length=15, blank=True, null=True)  # Field name made lowercase.
    agent_name = models.CharField(db_column='Agent_Name', max_length=50, blank=True, null=True)  # Field name made lowercase.
    agent_mobile = models.CharField(max_length=10)
    agentid = models.AutoField(db_column='AGENTID', primary_key=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'agents'


class AttachedDocs(models.Model):
    refid = models.AutoField(primary_key=True)
    policy_no = models.CharField(max_length=20)
    doc_type = models.CharField(max_length=20)
    docs = models.TextField(blank=True, null=True)
    ext = models.CharField(max_length=10, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'attached_docs'


class AuthGroup(models.Model):
    name = models.CharField(unique=True, max_length=150)

    class Meta:
        managed = False
        db_table = 'auth_group'


class AuthGroupPermissions(models.Model):
    group = models.ForeignKey(AuthGroup, models.DO_NOTHING)
    permission = models.ForeignKey('AuthPermission', models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'auth_group_permissions'
        unique_together = (('group', 'permission'),)


class AuthPermission(models.Model):
    name = models.CharField(max_length=255)
    content_type = models.ForeignKey('DjangoContentType', models.DO_NOTHING)
    codename = models.CharField(max_length=100)

    class Meta:
        managed = False
        db_table = 'auth_permission'
        unique_together = (('content_type', 'codename'),)


class AuthUser(models.Model):
    password = models.CharField(max_length=128)
    last_login = models.DateTimeField(blank=True, null=True)
    is_superuser = models.IntegerField()
    username = models.CharField(unique=True, max_length=150)
    first_name = models.CharField(max_length=150)
    last_name = models.CharField(max_length=150)
    email = models.CharField(max_length=254)
    is_staff = models.IntegerField()
    is_active = models.IntegerField()
    date_joined = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'auth_user'


class AuthUserGroups(models.Model):
    user = models.ForeignKey(AuthUser, models.DO_NOTHING)
    group = models.ForeignKey(AuthGroup, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'auth_user_groups'
        unique_together = (('user', 'group'),)


class AuthUserUserPermissions(models.Model):
    user = models.ForeignKey(AuthUser, models.DO_NOTHING)
    permission = models.ForeignKey(AuthPermission, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'auth_user_user_permissions'
        unique_together = (('user', 'permission'),)


class Branchdecs(models.Model):
    date = models.DateTimeField(db_column='DATE', blank=True, null=True)  # Field name made lowercase.
    bookno = models.IntegerField(db_column='BOOKNO', blank=True, null=True)  # Field name made lowercase.
    branchdecsid = models.IntegerField(db_column='BRANCHDECSID', primary_key=True)  # Field name made lowercase.
    declarer = models.CharField(db_column='DECLARER', max_length=40, blank=True, null=True)  # Field name made lowercase.
    declaration = models.DecimalField(db_column='DECLARATION', max_digits=19, decimal_places=4, blank=True, null=True)  # Field name made lowercase.
    start = models.CharField(db_column='START', max_length=8, blank=True, null=True)  # Field name made lowercase.
    end = models.DateTimeField(db_column='END', blank=True, null=True)  # Field name made lowercase.
    userid = models.CharField(db_column='USERID', max_length=8, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'branchdecs'


class Branches(models.Model):
    group_code = models.CharField(db_column='GROUP_CODE', primary_key=True, max_length=6)  # Field name made lowercase.
    group_name = models.CharField(db_column='GROUP_NAME', max_length=35, blank=True, null=True)  # Field name made lowercase.
    manager = models.CharField(db_column='MANAGER', max_length=35, blank=True, null=True)  # Field name made lowercase.
    tel_no = models.CharField(db_column='TEL_NO', max_length=15, blank=True, null=True)  # Field name made lowercase.
    fax_no = models.CharField(db_column='FAX_NO', max_length=15, blank=True, null=True)  # Field name made lowercase.
    email = models.CharField(db_column='EMAIL', max_length=150, blank=True, null=True)  # Field name made lowercase.
    entry = models.DateTimeField(db_column='ENTRY', blank=True, null=True)  # Field name made lowercase.
    address = models.TextField(db_column='ADDRESS', blank=True, null=True)  # Field name made lowercase.
    province = models.CharField(db_column='PROVINCE', max_length=20, blank=True, null=True)  # Field name made lowercase.
    status = models.CharField(db_column='STATUS', max_length=10, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'branches'


class Business(models.Model):
    refid = models.AutoField(primary_key=True)
    raw = models.JSONField()

    class Meta:
        managed = False
        db_table = 'business'


class CallCenter(models.Model):
    user_id = models.IntegerField()
    updated_at = models.DateTimeField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'call_center'


class Cash(models.Model):
    cashid = models.IntegerField(db_column='CASHID', primary_key=True)  # Field name made lowercase.
    code = models.CharField(db_column='CODE', max_length=3, blank=True, null=True)  # Field name made lowercase.
    description = models.CharField(db_column='DESCRIPTION', max_length=40, blank=True, null=True)  # Field name made lowercase.
    cost = models.DecimalField(db_column='COST', max_digits=19, decimal_places=4, blank=True, null=True)  # Field name made lowercase.
    value = models.DecimalField(db_column='VALUE', max_digits=19, decimal_places=4, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'cash'


class Category(models.Model):
    group_code = models.CharField(db_column='GROUP_CODE', primary_key=True, max_length=6)  # Field name made lowercase.
    product_code = models.CharField(db_column='PRODUCT_CODE', max_length=3)  # Field name made lowercase.
    category_code = models.CharField(db_column='CATEGORY_CODE', max_length=3, blank=True, null=True)  # Field name made lowercase.
    description = models.CharField(db_column='DESCRIPTION', max_length=30, blank=True, null=True)  # Field name made lowercase.
    family = models.CharField(db_column='FAMILY', max_length=1, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'category'


class Claim(models.Model):
    polno = models.IntegerField(db_column='POLNO', blank=True, null=True)  # Field name made lowercase.
    deceased_name = models.CharField(db_column='DECEASED_NAME', max_length=40, blank=True, null=True)  # Field name made lowercase.
    deceased_idno = models.CharField(db_column='DECEASED_IDNO', max_length=40, blank=True, null=True)  # Field name made lowercase.
    deceased_dob = models.DateField(db_column='DECEASED_DOB', blank=True, null=True)  # Field name made lowercase.
    relationship = models.CharField(db_column='RELATIONSHIP', max_length=40, blank=True, null=True)  # Field name made lowercase.
    date_of_death = models.DateField(db_column='DATE_OF_DEATH', blank=True, null=True)  # Field name made lowercase.
    cause_of_death = models.CharField(db_column='CAUSE_OF_DEATH', max_length=40, blank=True, null=True)  # Field name made lowercase.
    claim_date = models.DateField(db_column='CLAIM_DATE', blank=True, null=True)  # Field name made lowercase.
    claim_ttype = models.CharField(db_column='CLAIM_TTYPE', max_length=50, blank=True, null=True)  # Field name made lowercase.
    claim_detailss = models.CharField(db_column='CLAIM_DETAILSS', max_length=50, blank=True, null=True)  # Field name made lowercase.
    user_id = models.CharField(db_column='USER_ID', max_length=40, blank=True, null=True)  # Field name made lowercase.
    date_stamp = models.DateField(db_column='DATE_STAMP', blank=True, null=True)  # Field name made lowercase.
    claimid = models.IntegerField(db_column='CLAIMID', primary_key=True)  # Field name made lowercase.
    deceased_type = models.CharField(db_column='DECEASED_TYPE', max_length=40, blank=True, null=True)  # Field name made lowercase.
    claim_amount = models.DecimalField(db_column='CLAIM_AMOUNT', max_digits=19, decimal_places=4, blank=True, null=True)  # Field name made lowercase.
    status = models.CharField(db_column='STATUS', max_length=40, blank=True, null=True)  # Field name made lowercase.
    reason = models.CharField(db_column='REASON', max_length=40, blank=True, null=True)  # Field name made lowercase.
    authorised_by = models.CharField(db_column='AUTHORISED_BY', max_length=40, blank=True, null=True)  # Field name made lowercase.
    authorised_date = models.DateField(db_column='AUTHORISED_DATE', blank=True, null=True)  # Field name made lowercase.
    amount_paid = models.DecimalField(db_column='AMOUNT_PAID', max_digits=19, decimal_places=4, blank=True, null=True)  # Field name made lowercase.
    status_date = models.DateField(db_column='STATUS_DATE', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'claim'


class ComplainsSuggestions(models.Model):
    comsus_id = models.AutoField(primary_key=True)
    created_on = models.DateTimeField()
    category = models.CharField(max_length=10, blank=True, null=True)
    compclass = models.CharField(db_column='CompClass', max_length=15, blank=True, null=True)  # Field name made lowercase.
    complainant = models.CharField(db_column='Complainant', max_length=30, blank=True, null=True)  # Field name made lowercase.
    relatedto = models.CharField(db_column='RelatedTo', max_length=30, blank=True, null=True)  # Field name made lowercase.
    narration = models.TextField(db_column='Narration', blank=True, null=True)  # Field name made lowercase.
    recordby = models.CharField(db_column='RecordBy', max_length=20, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'complains_suggestions'


class ConfigSms(models.Model):
    item_id = models.IntegerField(primary_key=True)
    username = models.CharField(max_length=35, blank=True, null=True)
    password = models.CharField(max_length=255, blank=True, null=True)
    token = models.TextField(blank=True, null=True)
    url_path = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'config_sms'


class Customers(models.Model):
    cusno = models.CharField(db_column='CUSNO', primary_key=True, max_length=15)  # Field name made lowercase.
    othername = models.CharField(db_column='OTHERNAME', max_length=45, blank=True, null=True)  # Field name made lowercase.
    surname = models.CharField(db_column='SURNAME', max_length=45, blank=True, null=True)  # Field name made lowercase.
    gender = models.CharField(db_column='GENDER', max_length=7, blank=True, null=True)  # Field name made lowercase.
    idtype = models.CharField(db_column='IDTYPE', max_length=15, blank=True, null=True)  # Field name made lowercase.
    idno = models.CharField(db_column='IDNO', max_length=20, blank=True, null=True)  # Field name made lowercase.
    birthdate = models.DateField(db_column='BIRTHDATE', blank=True, null=True)  # Field name made lowercase.
    agejoined = models.IntegerField(db_column='AGEJOINED', blank=True, null=True)  # Field name made lowercase.
    mobile = models.CharField(db_column='MOBILE', max_length=15, blank=True, null=True)  # Field name made lowercase.
    telwork = models.CharField(db_column='TELWORK', max_length=15, blank=True, null=True)  # Field name made lowercase.
    email = models.CharField(db_column='EMAIL', max_length=180, blank=True, null=True)  # Field name made lowercase.
    address = models.TextField(db_column='ADDRESS', blank=True, null=True)  # Field name made lowercase.
    ben_name = models.CharField(db_column='BEN_NAME', max_length=40, blank=True, null=True)  # Field name made lowercase.
    ben_telno = models.CharField(db_column='BEN_TELNO', max_length=15, blank=True, null=True)  # Field name made lowercase.
    ben_address = models.TextField(db_column='BEN_ADDRESS', blank=True, null=True)  # Field name made lowercase.
    comments = models.TextField(db_column='COMMENTS', blank=True, null=True)  # Field name made lowercase.
    status = models.CharField(db_column='STATUS', max_length=20, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'customers'


class Datadecs(models.Model):
    date = models.DateTimeField(db_column='DATE', blank=True, null=True)  # Field name made lowercase.
    bookno = models.CharField(db_column='BOOKNO', max_length=8, blank=True, null=True)  # Field name made lowercase.
    datadecsid = models.IntegerField(db_column='DATADECSID', primary_key=True)  # Field name made lowercase.
    session = models.CharField(db_column='SESSION', max_length=8, blank=True, null=True)  # Field name made lowercase.
    declaration = models.DecimalField(db_column='DECLARATION', max_digits=19, decimal_places=4, blank=True, null=True)  # Field name made lowercase.
    start = models.CharField(db_column='START', max_length=8, blank=True, null=True)  # Field name made lowercase.
    end = models.DateTimeField(db_column='END', blank=True, null=True)  # Field name made lowercase.
    userid = models.CharField(db_column='USERID', max_length=8, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'datadecs'


class Debtors(models.Model):
    receiptno = models.IntegerField(db_column='RECEIPTNO', primary_key=True)  # Field name made lowercase.
    polno = models.IntegerField(db_column='POLNO', blank=True, null=True)  # Field name made lowercase.
    entry = models.DateField(db_column='ENTRY', blank=True, null=True)  # Field name made lowercase.
    description = models.CharField(db_column='DESCRIPTION', max_length=22, blank=True, null=True)  # Field name made lowercase.
    newrec = models.IntegerField(db_column='NEWREC', blank=True, null=True)  # Field name made lowercase.
    amount = models.DecimalField(db_column='AMOUNT', max_digits=19, decimal_places=4, blank=True, null=True)  # Field name made lowercase.
    narration = models.TextField(db_column='NARRATION', blank=True, null=True)  # Field name made lowercase.
    agent_no = models.CharField(db_column='AGENT_NO', max_length=15, blank=True, null=True)  # Field name made lowercase.
    user_id = models.CharField(db_column='USER_ID', max_length=35, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'debtors'


class Depends(models.Model):
    entry_id = models.CharField(db_column='ENTRY_ID', primary_key=True, max_length=15)  # Field name made lowercase.
    polno = models.IntegerField(db_column='POLNO')  # Field name made lowercase.
    fullname = models.CharField(db_column='FULLNAME', max_length=50)  # Field name made lowercase.
    idno = models.CharField(db_column='IDNO', max_length=15)  # Field name made lowercase.
    birthdate = models.DateField(db_column='BIRTHDATE')  # Field name made lowercase.
    relationship = models.CharField(db_column='RELATIONSHIP', max_length=15, blank=True, null=True)  # Field name made lowercase.
    age = models.IntegerField(db_column='AGE', blank=True, null=True)  # Field name made lowercase.
    entry = models.DateField(db_column='ENTRY')  # Field name made lowercase.
    exit_cause = models.CharField(db_column='EXIT_CAUSE', max_length=35, blank=True, null=True)  # Field name made lowercase.
    exit_date = models.DateField(db_column='EXIT_DATE', blank=True, null=True)  # Field name made lowercase.
    user_id = models.CharField(db_column='USER_ID', max_length=35, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'depends'
        unique_together = (('entry_id', 'polno'),)


class DjangoAdminLog(models.Model):
    action_time = models.DateTimeField()
    object_id = models.TextField(blank=True, null=True)
    object_repr = models.CharField(max_length=200)
    action_flag = models.PositiveSmallIntegerField()
    change_message = models.TextField()
    content_type = models.ForeignKey('DjangoContentType', models.DO_NOTHING, blank=True, null=True)
    user = models.ForeignKey(AuthUser, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'django_admin_log'


class DjangoContentType(models.Model):
    app_label = models.CharField(max_length=100)
    model = models.CharField(max_length=100)

    class Meta:
        managed = False
        db_table = 'django_content_type'
        unique_together = (('app_label', 'model'),)


class DjangoMigrations(models.Model):
    app = models.CharField(max_length=255)
    name = models.CharField(max_length=255)
    applied = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'django_migrations'


class DjangoSession(models.Model):
    session_key = models.CharField(primary_key=True, max_length=40)
    session_data = models.TextField()
    expire_date = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'django_session'


class Expenses(models.Model):
    exp_code = models.CharField(primary_key=True, max_length=15)
    category = models.CharField(max_length=35, blank=True, null=True)
    desc = models.CharField(max_length=255, blank=True, null=True)
    amount = models.DecimalField(max_digits=10, decimal_places=4, blank=True, null=True)
    entry = models.DateField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'expenses'


class ExternalServices(models.Model):
    procode = models.CharField(primary_key=True, max_length=15)
    category = models.CharField(max_length=25, blank=True, null=True)
    start_age = models.SmallIntegerField(blank=True, null=True)
    end_age = models.SmallIntegerField(blank=True, null=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    pro_group = models.CharField(max_length=35, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'external_services'


class FailedJobs(models.Model):
    id = models.BigAutoField(primary_key=True)
    uuid = models.CharField(unique=True, max_length=255)
    connection = models.TextField()
    queue = models.TextField()
    payload = models.TextField()
    exception = models.TextField()
    failed_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'failed_jobs'


class Groups(models.Model):
    group_id = models.CharField(primary_key=True, max_length=15)
    parent_id = models.CharField(max_length=35, blank=True, null=True)
    description = models.CharField(max_length=50, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'groups'


class Incrrecords(models.Model):
    indexidcol = models.IntegerField(db_column='INDEXIDCOL', primary_key=True)  # Field name made lowercase.
    product = models.CharField(db_column='PRODUCT', max_length=50, blank=True, null=True)  # Field name made lowercase.
    datee = models.DateField(db_column='DATEE', blank=True, null=True)  # Field name made lowercase.
    amount = models.DecimalField(db_column='AMOUNT', max_digits=19, decimal_places=4, blank=True, null=True)  # Field name made lowercase.
    details = models.CharField(db_column='DETAILS', max_length=50, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'incrrecords'


class Migrations(models.Model):
    migration = models.CharField(max_length=255)
    batch = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'migrations'

class OnlineLogins(models.Model):
    login_id = models.AutoField(primary_key=True)
    mobile_no = models.CharField(max_length=15, blank=True, null=True)
    fullname = models.CharField(max_length=255, blank=True, null=True)
    gender = models.CharField(max_length=11, blank=True, null=True)
    birthdate = models.DateField(blank=True, null=True)
    home_address = models.CharField(max_length=255, blank=True, null=True)
    user = models.ForeignKey('AuthUser', models.DO_NOTHING, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'online_logins'

class Otp(models.Model):
    id = models.BigAutoField(primary_key=True)
    code = models.CharField(max_length=255)
    user_id = models.IntegerField()
    verified = models.IntegerField()
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'otp'


class PasswordResets(models.Model):
    email = models.CharField(max_length=255)
    token = models.CharField(max_length=255)
    created_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'password_resets'


class Payments(models.Model):
    receiptno = models.IntegerField(db_column='RECEIPTNO', primary_key=True)  # Field name made lowercase.
    polno = models.IntegerField(db_column='POLNO', blank=True, null=True)  # Field name made lowercase.
    entry = models.DateField(db_column='ENTRY', blank=True, null=True)  # Field name made lowercase.
    description = models.CharField(db_column='DESCRIPTION', max_length=30, blank=True, null=True)  # Field name made lowercase.
    amount = models.DecimalField(db_column='AMOUNT', max_digits=19, decimal_places=4, blank=True, null=True)  # Field name made lowercase.
    narration = models.TextField(db_column='NARRATION', blank=True, null=True)  # Field name made lowercase.
    agent_no = models.CharField(db_column='AGENT_NO', max_length=15, blank=True, null=True)  # Field name made lowercase.
    user_id = models.CharField(db_column='USER_ID', max_length=35, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'payments'


class PersonalAccessTokens(models.Model):
    id = models.BigAutoField(primary_key=True)
    tokenable_type = models.CharField(max_length=255)
    tokenable_id = models.PositiveBigIntegerField()
    name = models.CharField(max_length=255)
    token = models.CharField(unique=True, max_length=64)
    abilities = models.TextField(blank=True, null=True)
    last_used_at = models.DateTimeField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'personal_access_tokens'


class Products(models.Model):
    stockcode = models.CharField(db_column='STOCKCODE', primary_key=True, max_length=15)  # Field name made lowercase.
    startage = models.PositiveIntegerField(db_column='STARTAGE')  # Field name made lowercase.
    endage = models.PositiveIntegerField(db_column='ENDAGE')  # Field name made lowercase.
    description = models.TextField(db_column='DESCRIPTION')  # Field name made lowercase.
    dependants = models.PositiveIntegerField(db_column='DEPENDANTS', blank=True, null=True)  # Field name made lowercase.
    spouses = models.PositiveIntegerField(db_column='SPOUSES', blank=True, null=True)  # Field name made lowercase.
    category = models.CharField(db_column='CATEGORY', max_length=6, blank=True, null=True)  # Field name made lowercase.
    price = models.DecimalField(db_column='PRICE', max_digits=10, decimal_places=4)  # Field name made lowercase.
    adminfee = models.DecimalField(db_column='ADMINFEE', max_digits=10, decimal_places=4)  # Field name made lowercase.
    benifit = models.CharField(db_column='BENIFIT', max_length=50)  # Field name made lowercase.
    reinsurecode = models.CharField(db_column='REINSURECODE', max_length=50, blank=True, null=True)  # Field name made lowercase.
    reprice = models.DecimalField(db_column='REPRICE', max_digits=10, decimal_places=4, blank=True, null=True)  # Field name made lowercase.
    userid = models.CharField(db_column='USERID', max_length=15, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'products'


class Receipts(models.Model):
    bookno = models.CharField(db_column='BOOKNO', primary_key=True, max_length=15)  # Field name made lowercase.
    entry = models.DateTimeField(db_column='ENTRY')  # Field name made lowercase.
    start = models.IntegerField(db_column='START')  # Field name made lowercase.
    end = models.IntegerField(db_column='END')  # Field name made lowercase.
    serialno = models.CharField(db_column='SERIALNO', max_length=35, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'receipts'


class ReceiptsCollections(models.Model):
    bookno = models.OneToOneField(Receipts, models.DO_NOTHING, db_column='BOOKNO', primary_key=True)  # Field name made lowercase.
    branch = models.CharField(db_column='BRANCH', max_length=40, blank=True, null=True)  # Field name made lowercase.
    collector = models.CharField(db_column='COLLECTOR', max_length=40, blank=True, null=True)  # Field name made lowercase.
    issued = models.DateTimeField(db_column='ISSUED', blank=True, null=True)  # Field name made lowercase.
    closed = models.DateTimeField(db_column='CLOSED', blank=True, null=True)  # Field name made lowercase.
    reason = models.CharField(db_column='REASON', max_length=15, blank=True, null=True)  # Field name made lowercase.
    reference = models.CharField(db_column='REFERENCE', max_length=35, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'receipts_collections'


class Reissuebook(models.Model):
    rebookid = models.IntegerField(db_column='REBOOKID', primary_key=True)  # Field name made lowercase.
    date = models.DateField(db_column='DATE', blank=True, null=True)  # Field name made lowercase.
    booknr = models.IntegerField(db_column='BOOKNR', blank=True, null=True)  # Field name made lowercase.
    newagentname = models.CharField(db_column='NEWAGENTNAME', max_length=50, blank=True, null=True)  # Field name made lowercase.
    newagent = models.CharField(db_column='NEWAGENT', max_length=50, blank=True, null=True)  # Field name made lowercase.
    newgroup = models.CharField(db_column='NEWGROUP', max_length=50, blank=True, null=True)  # Field name made lowercase.
    postorby = models.CharField(db_column='POSTORBY', max_length=50, blank=True, null=True)  # Field name made lowercase.
    a1 = models.CharField(db_column='A1', max_length=50, blank=True, null=True)  # Field name made lowercase.
    b2 = models.CharField(db_column='B2', max_length=50, blank=True, null=True)  # Field name made lowercase.
    c3 = models.CharField(db_column='C3', max_length=50, blank=True, null=True)  # Field name made lowercase.
    d4 = models.CharField(db_column='D4', max_length=50, blank=True, null=True)  # Field name made lowercase.
    e5 = models.CharField(db_column='E5', max_length=50, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'reissuebook'


class Roles(models.Model):
    role = models.CharField(max_length=255)

    class Meta:
        managed = False
        db_table = 'roles'


class Services(models.Model):
    trans_no = models.IntegerField(primary_key=True)
    cusno = models.CharField(max_length=15, blank=True, null=True)
    subsitem = models.CharField(max_length=15, blank=True, null=True)
    signup = models.DateTimeField(blank=True, null=True)
    entry_by = models.CharField(max_length=35, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'services'



class SpeedinfoStorageDatabase(models.Model):
    view_name = models.CharField(max_length=255)
    method = models.CharField(max_length=8)
    anon_calls = models.PositiveIntegerField()
    cache_hits = models.PositiveIntegerField()
    sql_total_time = models.FloatField()
    sql_total_count = models.PositiveIntegerField()
    total_calls = models.PositiveIntegerField()
    total_time = models.FloatField()

    class Meta:
        managed = False
        db_table = 'speedinfo_storage_database'
        unique_together = (('view_name', 'method'),)



class Subscriptions(models.Model):
    policy_no = models.IntegerField(db_column='POLICY_NO', primary_key=True)  # Field name made lowercase.
    other_no = models.CharField(db_column='OTHER_NO', max_length=15)  # Field name made lowercase.
    product_code = models.CharField(db_column='PRODUCT_CODE', max_length=10, blank=True, null=True)  # Field name made lowercase.
    group_code = models.CharField(db_column='GROUP_CODE', max_length=6, blank=True, null=True)  # Field name made lowercase.
    branch = models.CharField(db_column='BRANCH', max_length=35, blank=True, null=True)  # Field name made lowercase.
    agent_code = models.CharField(db_column='AGENT_CODE', max_length=8, blank=True, null=True)  # Field name made lowercase.
    entry_date = models.DateField(db_column='ENTRY_DATE', blank=True, null=True)  # Field name made lowercase.
    exit_date = models.DateField(db_column='EXIT_DATE', blank=True, null=True)  # Field name made lowercase.
    exit_cause = models.CharField(db_column='EXIT_CAUSE', max_length=10, blank=True, null=True)  # Field name made lowercase.
    cancel_reason = models.CharField(db_column='CANCEL_REASON', max_length=150, blank=True, null=True)  # Field name made lowercase.
    cancel_entry = models.DateField(db_column='CANCEL_ENTRY', blank=True, null=True)  # Field name made lowercase.
    cover_amount = models.DecimalField(db_column='COVER_AMOUNT', max_digits=19, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    cover_date = models.DateField(db_column='COVER_DATE', blank=True, null=True)  # Field name made lowercase.
    premium = models.DecimalField(db_column='PREMIUM', max_digits=19, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    balance = models.DecimalField(db_column='BALANCE', max_digits=19, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    totalrisk = models.DecimalField(db_column='TOTALRISK', max_digits=19, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    last_paid = models.DateField(db_column='LAST_PAID', blank=True, null=True)  # Field name made lowercase.
    user_id = models.CharField(db_column='USER_ID', max_length=15, blank=True, null=True)  # Field name made lowercase.
    status = models.CharField(db_column='STATUS', max_length=10, blank=True, null=True)  # Field name made lowercase.
    created_on = models.DateTimeField(db_column='CREATED_ON', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'subscriptions'
        unique_together = (('policy_no', 'other_no'),)


class Templates(models.Model):
    tem_id = models.IntegerField(primary_key=True)
    temp_category = models.CharField(max_length=5)
    title = models.CharField(max_length=150)
    subject = models.CharField(max_length=150, blank=True, null=True)
    contents = models.TextField()
    params = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'templates'


class Users(models.Model):
    fullname = models.CharField(max_length=50, blank=True, null=True)
    username = models.CharField(max_length=20, blank=True, null=True)
    password = models.CharField(max_length=255, blank=True, null=True)
    level = models.CharField(max_length=15, blank=True, null=True)
    email = models.CharField(max_length=255, blank=True, null=True)
    entry = models.DateTimeField(blank=True, null=True)
    branch = models.CharField(max_length=100, blank=True, null=True)
    role = models.CharField(max_length=255, blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    deleted_at = models.DateTimeField(blank=True, null=True)
    email_verified_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)
    phone = models.CharField(max_length=255, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'users'



class UserVisitUservisit(models.Model):
    timestamp = models.DateTimeField()
    session_key = models.CharField(max_length=40)
    remote_addr = models.CharField(max_length=100)
    ua_string = models.TextField()
    uuid = models.CharField(unique=True, max_length=32)
    hash = models.CharField(unique=True, max_length=32)
    user = models.ForeignKey('AuthUser', models.DO_NOTHING)
    created_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'user_visit_uservisit'
