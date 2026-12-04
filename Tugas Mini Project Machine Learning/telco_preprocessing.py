
import numpy as np
import pandas as pd

from sklearn.base import BaseEstimator, TransformerMixin
from sklearn.utils.validation import check_is_fitted


class TotalChargesCleaner(TransformerMixin, BaseEstimator):

    @staticmethod
    def _parse(X):

        # Memastikan masukan berbentuk DataFrame
        if not isinstance(X, pd.DataFrame):
            raise TypeError(
                "Masukan harus berupa DataFrame."
            )

        if not X.columns.is_unique:
            raise ValueError(
                "Nama kolom tidak boleh berulang."
            )

        required = {"tenure", "TotalCharges"}

        if not required.issubset(X.columns):
            raise ValueError(
                "Kolom tenure dan TotalCharges "
                "wajib tersedia."
            )

        # Menjaga data masukan tetap asli
        data = X.copy(deep=True)

        # Memeriksa nilai tenure
        tenure = pd.to_numeric(
            data["tenure"],
            errors="coerce"
        ).astype(float)

        if (
            not np.isfinite(tenure).all()
            or tenure.lt(0).any()
            or tenure.mod(1).ne(0).any()
        ):
            raise ValueError(
                "tenure harus berupa bilangan "
                "bulat nonnegatif."
            )

        # Mengenali nilai kosong yang sebenarnya
        text = (
            data["TotalCharges"]
            .astype("string")
            .str.strip()
        )

        missing = (
            text.isna()
            | text.eq("").fillna(False)
        )

        # Konversi numerik
        charges = pd.to_numeric(
            text.mask(missing),
            errors="coerce"
        ).astype(float)

        # Menolak masukan yang tidak valid
        invalid = (
            ~missing
            & (
                charges.isna()
                | ~np.isfinite(charges)
                | charges.lt(0)
            )
        )

        if invalid.any():
            raise ValueError(
                "TotalCharges memuat nilai nonnumerik, "
                "tak hingga, atau negatif."
            )

        data["TotalCharges"] = charges

        return data, tenure


    def fit(self, X, y=None):

        data, tenure = self._parse(X)

        # Median cadangan hanya dipelajari
        # dari nilai valid dengan tenure positif
        observed = data.loc[
            tenure.gt(0),
            "TotalCharges"
        ].dropna()

        if observed.empty:
            raise ValueError(
                "Median cadangan tidak dapat dipelajari."
            )

        self.fallback_median_ = float(
            observed.median()
        )

        self.feature_names_in_ = np.asarray(
            X.columns,
            dtype=object
        )

        self.n_features_in_ = X.shape[1]

        return self


    def transform(self, X):

        check_is_fitted(
            self,
            ["fallback_median_", "feature_names_in_"]
        )

        data, tenure = self._parse(X)

        # Memastikan susunan fitur konsisten
        if list(data.columns) != list(
            self.feature_names_in_
        ):
            raise ValueError(
                "Nama dan urutan kolom berbeda "
                "dari data fit."
            )

        # Imputasi kontekstual
        zero_mask = (
            data["TotalCharges"].isna()
            & tenure.eq(0)
        )

        data.loc[
            zero_mask,
            "TotalCharges"
        ] = 0.0

        # Imputasi median sebagai cadangan
        data["TotalCharges"] = (
            data["TotalCharges"]
            .fillna(self.fallback_median_)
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

        return self.feature_names_in_.copy()
