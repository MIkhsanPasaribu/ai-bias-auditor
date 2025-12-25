"""
AI Bias Auditor
Sistem audit otomatis untuk deteksi bias dalam model AI persetujuan kredit
"""

__version__ = '1.0.0'
__author__ = 'M. Ikhsan Pasaribu'
__email__ = 'mikhsanpasaribu@gmail.com'

from .bias_auditor import AIBiasAuditor
from .data_generator import CreditDataGenerator

__all__ = ['AIBiasAuditor', 'CreditDataGenerator']
