class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        mevcut_yukseklik = 0
        en_yuksek = 0
        
        for g in gain:
            mevcut_yukseklik += g
            if mevcut_yukseklik > en_yuksek:
                en_yuksek = mevcut_yukseklik
                
        return en_yuksek