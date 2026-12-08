class Solution(object):
    def distanceTraveled(self, mainTank, additionalTank):
        """
        :type mainTank: int
        :type additionalTank: int
        :rtype: int
        """
        distance = 0
        
        while mainTank >= 5:
            # Each 5 units of mainTank fuel allow for 50 units of distance
            distance += 50
            mainTank -= 5
            
            # Add 1 unit of fuel from the additionalTank if available
            if additionalTank > 0:
                mainTank += 1
                additionalTank -= 1
        
        # Add remaining fuel in mainTank to distance (each unit gives 10 distance)
        distance += mainTank * 10
        return distance
