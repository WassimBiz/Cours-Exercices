from math import radians, sin, cos, sqrt, atan2

class GeoUtils:
    EARTH_RADIUS_KM = 6371
    
    @staticmethod
    def haversine(coord1, coord2):
        """Calcule la distance entre deux coordonnées GPS"""
        lat1, lon1 = map(radians, coord1)
        lat2, lon2 = map(radians, coord2)
        
        dlat = lat2 - lat1
        dlon = lon2 - lon1
        
        a = sin(dlat/2)**2 + cos(lat1)*cos(lat2)*sin(dlon/2)**2
        return 2 * atan2(sqrt(a), sqrt(1-a)) * GeoUtils.EARTH_RADIUS_KM

    @staticmethod
    def is_near(coord1, coord2, max_distance_km=1.0):
        return GeoUtils.haversine(coord1, coord2) <= max_distance_km