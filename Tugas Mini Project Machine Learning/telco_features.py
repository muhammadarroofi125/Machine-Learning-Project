
import numpy as np
import pandas as pd

from sklearn.base import BaseEstimator, TransformerMixin
from sklearn.utils.validation import check_is_fitted

from telco_validation import (
    INTERNET_ADDONS,
    quality_rule_masks
)


class TelcoFeatureEngineer(TransformerMixin, BaseEstimator):

    def __init__(self, enabled=True):

        self.enabled = enabled


    @staticmethod
    def _check_input(X):

        masks = quality_rule_masks(X)

        if masks.any().any():

            raise ValueError(
                "Data harus lolos validasi terlebih dahulu."
            )


    def fit(self, X, y=None):

        self._check_input(X)

        self.feature_names_in_ = np.asarray(
            X.columns,
            dtype=object
        )

        self.n_features_in_ = X.shape[1]

        return self


    def transform(self, X):

        check_is_fitted(
            self,
            "feature_names_in_"
        )

        self._check_input(X)

        if list(X.columns) != list(self.feature_names_in_):

            raise ValueError(
                "Urutan fitur tidak sesuai."
            )

        # Mempertahankan data masukan asli
        data = X.copy(deep=True)

        # Skenario A: tanpa fitur tambahan
        if not self.enabled:

            return data

        # Skenario B: dengan fitur tambahan
        tenure = pd.to_numeric(
            data["tenure"]
        ).to_numpy(dtype=float)

        charges = pd.to_numeric(
            data["TotalCharges"]
        ).to_numpy(dtype=float)

        # 1. TenureGroup
        data["TenureGroup"] = np.select(

            [
                tenure <= 12,
                tenure <= 24,
                tenure <= 48
            ],

            [
                "0-12",
                "13-24",
                "25-48"
            ],

            default="49+"
        )

        # 2. HasAutoPayment
        data["HasAutoPayment"] = (

            data["PaymentMethod"].isin([
                "Bank transfer (automatic)",
                "Credit card (automatic)"
            ])

            .astype("int64")
        )

        # 3. HasInternet
        data["HasInternet"] = (

            data["InternetService"].isin([
                "DSL",
                "Fiber optic"
            ])

            .astype("int64")
        )

        # 4. TotalServices
        data["TotalServices"] = (

            data["PhoneService"].eq("Yes").astype("int64")

            + data["HasInternet"]

            + data[INTERNET_ADDONS].eq("Yes").sum(axis=1)

        ).astype("int64")

        # 5. AverageMonthlySpending
        # Pembagian hanya dilakukan jika tenure > 0
        data["AverageMonthlySpending"] = np.divide(

            charges,

            tenure,

            out=np.zeros_like(charges),

            where=tenure > 0
        )

        return data


    def get_feature_names_out(
        self,
        input_features=None
    ):

        check_is_fitted(
            self,
            "feature_names_in_"
        )

        if (
            input_features is not None
            and list(input_features)
            != list(self.feature_names_in_)
        ):

            raise ValueError(
                "Nama fitur tidak sesuai."
            )

        additional_features = [

            "TenureGroup",
            "HasAutoPayment",
            "HasInternet",
            "TotalServices",
            "AverageMonthlySpending"

        ] if self.enabled else []

        return np.asarray(

            list(self.feature_names_in_)
            + additional_features,

            dtype=object
        )
