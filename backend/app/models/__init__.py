from app.models.activity_log import SystemActivityLog
from app.models.scm_activity_log import ScmActivityLog
from app.models.audit_log import AuditLog
from app.models.sidebar_menu_label import SidebarMenuLabel
from app.models.admin_setting import AdminSetting
from app.models.attachment import Attachment, AttachmentEntityType
from app.models.beverage_order_record import BeverageOrderRecord
from app.models.company_vehicle import CompanyVehicle, VehicleOwnershipType
from app.models.dashboard_notice import DashboardNotice, DashboardNoticeType
from app.models.expiration_schedule import (
    ExpirationSchedule,
    ExpirationScheduleCategory,
    ExpirationScheduleStatus,
)
from app.models.install_file import InstallFile
from app.models.hr_account import HrAccount
from app.models.login_access_log import LoginAccessLog
from app.models.menu_access_log import MenuAccessLog
from app.models.menu_visibility_setting import MenuVisibilitySetting
from app.models.online_order_channel import OnlineOrderChannel
from app.models.network_credential import (
    NetworkCredential,
    NetworkCredentialCategory,
    NetworkCredentialImportance,
)
from app.models.paju_fire_insurance import PajuFireInsuranceContract
from app.models.software_item import SoftwareItem, SoftwareLicenseType
from app.models.vehicle_insurance_history import VehicleInsuranceHistory
from app.models.work_manual import WorkManual
from app.models.user import User
from app.models.inventory_schedule import InventorySchedule
from app.models.inventory_snapshot import InventorySnapshot
from app.models.inventory_job_run import InventoryJobRun
from app.models.inventory_alert_rule import InventoryAlertRule
from app.models.inventory_alert import InventoryAlert
from app.models.recall_application import (
    RecallApplication,
    RecallApplicationUploadBatch,
    RecallStatusHistory,
    RecallOrderBatch,
    RecallDuplicateResolutionHistory,
)
from app.models.recall_target import RecallTarget, RecallTargetUploadBatch

__all__ = [
    "AuditLog",
    "SidebarMenuLabel",
    "Attachment",
    "AttachmentEntityType",
    "AdminSetting",
    "BeverageOrderRecord",
    "CompanyVehicle",
    "DashboardNotice",
    "DashboardNoticeType",
    "ExpirationSchedule",
    "ExpirationScheduleCategory",
    "ExpirationScheduleStatus",
    "InstallFile",
    "HrAccount",
    "LoginAccessLog",
    "MenuAccessLog",
    "MenuVisibilitySetting",
    "OnlineOrderChannel",
    "NetworkCredential",
    "NetworkCredentialCategory",
    "NetworkCredentialImportance",
    "PajuFireInsuranceContract",
    "SystemActivityLog",
    "ScmActivityLog",
    "SoftwareItem",
    "SoftwareLicenseType",
    "VehicleInsuranceHistory",
    "VehicleOwnershipType",
    "WorkManual",
    "User",
    "InventorySchedule",
    "InventorySnapshot",
    "InventoryJobRun",
    "InventoryAlertRule",
    "InventoryAlert",
    "RecallApplication",
    "RecallApplicationUploadBatch",
    "RecallStatusHistory",
    "RecallOrderBatch",
    "RecallDuplicateResolutionHistory",
    "RecallTarget",
    "RecallTargetUploadBatch",
]
