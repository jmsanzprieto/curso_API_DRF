from rest_framework.throttling import UserRateThrottle, AnonRateThrottle

class FiveCallsPerMinuteThrottle(UserRateThrottle):
    rate = '5/min'

class TenCallsPerMinuteThrottle(UserRateThrottle):
    rate = '10/min'

# Puedes personalizar el rate para usuarios anónimos si es necesario
class AnonFiveCallsPerMinuteThrottle(AnonRateThrottle):
    rate = '5/min'