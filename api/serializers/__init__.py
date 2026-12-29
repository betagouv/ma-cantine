from .user import LoggedUserSerializer, UserInfoSerializer  # noqa: F401
from .canteen import (  # noqa: F401
    CanteenCheckSerializer,
    PublicCanteenSerializer,
    PublicCanteenPreviewSerializer,
    FullCanteenSerializer,
    CanteenPreviewSerializer,
    SatelliteCanteenSerializer,
    CanteenActionsSerializer,
    CanteenActionsLightSerializer,
    CanteenStatusSerializer,
    CanteenTeledeclarationSerializer,
    SatelliteTeledeclarationSerializer,
    MinimalCanteenSerializer,
    CanteenOpenDataSerializer,
    CanteenExportSerializer,
    CanteenMinistriesSerializer,
)
from .canteen_managers import (  # noqa: F401
    CanteenManagerInvitationSerializer,
    CanteenManagerSerializer,
    ManagingTeamSerializer,
)
from .diagnostic import (  # noqa: F401
    ManagerDiagnosticSerializer,
    PublicDiagnosticSerializer,
    FullDiagnosticSerializer,
    ApproDiagnosticSerializer,
    CentralKitchenDiagnosticSerializer,
    SimpleTeledeclarationDiagnosticSerializer,
    CompleteTeledeclarationDiagnosticSerializer,
    ApproDeferredTeledeclarationDiagnosticSerializer,
    SimpleApproOnlyTeledeclarationDiagnosticSerializer,
    CompleteApproOnlyTeledeclarationDiagnosticSerializer,
    DiagnosticAndCanteenSerializer,
    PublicApproDiagnosticSerializer,
    PublicServiceDiagnosticSerializer,
    DiagnosticCheckSerializer,
    DiagnosticRecapSerializer,
    DiagnosticSatelliteNombreRepasAnSerializer,
    DiagnosticSatelliteNombreRepasAnUpdateSerializer,
)
from .diagnostic_v2 import (  # noqa: F401
    DiagnosticV2Serializer,
    DiagnosticVoletApprovisionnementV2Serializer,
    DiagnosticVoletGaspillageV2Serializer,
    DiagnosticVoletDiversificationV2Serializer,
    DiagnosticVoletPlastiqueV2Serializer,
    DiagnosticVoletInformationV2Serializer,
)
from .diagnostic_teledeclaration import (  # noqa: F401
    DiagnosticTeledeclaredOpenDataSerializer,
    DiagnosticTeledeclaredSiteOpenDataSerializer,
)
from .wastemeasurement import WasteMeasurementSerializer  # noqa: F401
from .partnertype import PartnerTypeSerializer  # noqa: F401
from .blogpost import BlogPostSerializer  # noqa: F401
from .password import PasswordSerializer  # noqa: F401
from .teledeclaration import ShortTeledeclarationSerializer  # noqa: F401
from .diagnostic_teledeclaration_dates import (  # noqa: F401
    CampaignDatesSerializer,
    CampaignDatesFullSerializer,
)  # noqa: F401
from .purchase import (  # noqa: F401
    PurchaseSerializer,
    PurchaseOldSerializer,
    PurchaseSummarySerializer,
    PurchaseFactureSerializer,
    PurchasePercentageSummarySerializer,
    PurchaseExportSerializer,
    CanteenPurchasesSummarySerializer,
)
from .reservationexpe import ReservationExpeSerializer  # noqa: F401
from .vegetarianexpe import VegetarianExpeSerializer  # noqa: F401
from .message import MessageSerializer  # noqa: F401
from .review import ReviewSerializer  # noqa: F401
from .communityevent import CommunityEventSerializer  # noqa: F401
from .partner import PartnerSerializer, PartnerShortSerializer, PartnerContactSerializer  # noqa: F401
from .videotutorial import VideoTutorialSerializer  # noqa: F401
from .wasteaction import WasteActionSerializer, WasteActionWithActionsSerializer  # noqa: F401
from .resourceaction import ResourceActionSerializer, ResourceActionFullSerializer  # noqa: F401
from .statistics import CanteenStatisticsSerializer  # noqa: F401
from .invitation import InvitationSerializer, InvitationCreateSerializer  # noqa: F401
