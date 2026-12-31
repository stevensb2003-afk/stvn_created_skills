package com.gathin.tvhome;

import android.Manifest;
import android.app.Activity;
import android.app.AlertDialog;
import android.app.Dialog;
import android.content.ActivityNotFoundException;
import android.content.Intent;
import android.graphics.Color;
import android.graphics.Typeface;
import android.graphics.drawable.ColorDrawable;
import android.graphics.drawable.GradientDrawable;
import android.provider.Settings;
import android.view.Gravity;
import android.view.ViewGroup;
import android.view.Window;
import android.widget.LinearLayout;
import android.widget.TextView;
import android.widget.Toast;

import java.util.HashSet;
import java.util.List;
import java.util.Set;

/**
 * Native Google Account calendar selector + clean QR Photo Upload dialog shared by Classic and Minimal modes.
 */
final class CalendarUiHelper {

    static final int REQ_CALENDAR_PERMISSION = 43;

    interface OnCompanionChangedListener {
        void onCalendarUpdated(String newUrl, boolean privacy);
        void onPhotoUpdated(boolean hasPhoto);
    }

    private CalendarUiHelper() {
    }

    /** Opens a clean TV dialog listing ALL calendars from the TV's signed-in Google account(s). */
    static void showGoogleCalendarsPicker(Activity activity, Runnable onChanged) {
        if (!DeviceCalendarProvider.hasPermission(activity)) {
            activity.requestPermissions(new String[]{Manifest.permission.READ_CALENDAR}, REQ_CALENDAR_PERMISSION);
            return;
        }
        List<DeviceCalendarProvider.CalendarInfo> cals = DeviceCalendarProvider.listCalendars(activity);
        if (cals.isEmpty()) {
            new AlertDialog.Builder(activity)
                    .setTitle(R.string.calendar_title)
                    .setMessage(R.string.calendar_no_google_account_body)
                    .setPositiveButton(R.string.calendar_manage_google_account, (d, w) -> openGoogleAccountSettings(activity))
                    .setNegativeButton(android.R.string.cancel, null)
                    .show();
            return;
        }

        Set<String> hidden = new HashSet<>(CalendarStore.hiddenCalendarIds(activity));
        String[] labels = new String[cals.size()];
        boolean[] checked = new boolean[cals.size()];
        List<String> accounts = DeviceCalendarProvider.accountNames(cals);
        boolean multiAccount = accounts.size() > 1;
        for (int i = 0; i < cals.size(); i++) {
            DeviceCalendarProvider.CalendarInfo ci = cals.get(i);
            labels[i] = multiAccount && !ci.displayName.equalsIgnoreCase(ci.accountName)
                    ? (ci.displayName + " (" + ci.accountName + ")")
                    : ci.displayName;
            checked[i] = !hidden.contains(String.valueOf(ci.id));
        }

        new AlertDialog.Builder(activity)
                .setTitle(R.string.calendar_pick_google_title)
                .setMultiChoiceItems(labels, checked, (dialog, which, isChecked) -> {
                    String id = String.valueOf(cals.get(which).id);
                    if (isChecked) hidden.remove(id);
                    else hidden.add(id);
                })
                .setPositiveButton(android.R.string.ok, (d, w) -> {
                    CalendarStore.setHiddenCalendarIds(activity, hidden);
                    DeviceCalendarProvider.requestGoogleSync(activity);
                    if (onChanged != null) onChanged.run();
                })
                .setNeutralButton(R.string.calendar_manage_google_account, (d, w) -> openGoogleAccountSettings(activity))
                .setNegativeButton(android.R.string.cancel, null)
                .show();
    }

    /** Opens Android TV's Google Accounts & Sync settings so the user can sign in or add another Google account. */
    static void openGoogleAccountSettings(Activity activity) {
        Intent[] intents = {
                new Intent(Settings.ACTION_SYNC_SETTINGS),
                new Intent(Settings.ACTION_ADD_ACCOUNT),
                new Intent(Settings.ACTION_SETTINGS)
        };
        for (Intent intent : intents) {
            try {
                activity.startActivity(intent);
                return;
            } catch (ActivityNotFoundException | SecurityException ignored) {
            }
        }
        Toast.makeText(activity, R.string.not_available, Toast.LENGTH_LONG).show();
    }

    /** Clean QR dialog focused on uploading a custom 1080p background photo directly from your phone. */
    static Dialog showPairingDialog(Activity activity, Config cfg, OnCompanionChangedListener listener) {
        final float d = activity.getResources().getDisplayMetrics().density;
        final CalendarPairingServer server = new CalendarPairingServer();
        String currentUrl = CalendarStore.effectiveUrl(activity, cfg);
        boolean currentPrivacy = CalendarStore.isPrivacyMode(activity);
        boolean hasPhoto = CalendarStore.hasCustomWallpaper(activity);

        final Dialog dialog = new Dialog(activity);
        dialog.requestWindowFeature(Window.FEATURE_NO_TITLE);

        String pairUrl;
        try {
            pairUrl = server.start(currentUrl, currentPrivacy, hasPhoto, new CalendarPairingServer.Callback() {
                @Override
                public void onCalendarUrlSubmitted(String url, boolean privacy) {
                    CalendarStore.saveUrl(activity, url);
                    CalendarStore.setPrivacyMode(activity, privacy);
                    Toast.makeText(activity,
                            url.isEmpty() ? R.string.calendar_pair_cleared : R.string.calendar_pair_saved,
                            Toast.LENGTH_LONG).show();
                    if (listener != null) listener.onCalendarUpdated(url, privacy);
                    if (dialog.isShowing()) dialog.dismiss();
                }

                @Override
                public void onPhotoUploaded(byte[] jpegBytes) {
                    boolean ok = CalendarStore.saveCustomWallpaper(activity, jpegBytes);
                    Toast.makeText(activity,
                            ok ? R.string.custom_photo_saved : R.string.calendar_pair_error,
                            Toast.LENGTH_LONG).show();
                    if (ok && listener != null) listener.onPhotoUpdated(true);
                    if (ok && dialog.isShowing()) dialog.dismiss();
                }

                @Override
                public void onPhotoCleared() {
                    CalendarStore.clearCustomWallpaper(activity);
                    Toast.makeText(activity, R.string.custom_photo_cleared, Toast.LENGTH_SHORT).show();
                    if (listener != null) listener.onPhotoUpdated(false);
                }
            });
        } catch (Exception e) {
            server.stop();
            Toast.makeText(activity, R.string.calendar_pair_error, Toast.LENGTH_LONG).show();
            return null;
        }

        Typeface medium = Typeface.DEFAULT_BOLD;
        Typeface regular = Typeface.DEFAULT;
        try {
            medium = activity.getResources().getFont(R.font.outfit_medium);
            regular = activity.getResources().getFont(R.font.outfit_regular);
        } catch (Exception ignored) {
        }

        LinearLayout container = new LinearLayout(activity);
        container.setOrientation(LinearLayout.VERTICAL);
        int pad = (int) (28 * d);
        container.setPadding(pad, pad, pad, pad);
        GradientDrawable bg = new GradientDrawable();
        bg.setColor(0xF6111620);
        bg.setCornerRadius(22 * d);
        bg.setStroke((int) d, 0x24FFFFFF);
        container.setBackground(bg);

        TextView title = new TextView(activity);
        title.setText(R.string.photo_qr_title);
        title.setTextColor(0xFFFFFFFF);
        title.setTextSize(22f);
        title.setTypeface(medium);
        container.addView(title);

        LinearLayout row = new LinearLayout(activity);
        row.setOrientation(LinearLayout.HORIZONTAL);
        row.setGravity(Gravity.CENTER_VERTICAL);
        LinearLayout.LayoutParams rowLp = new LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT);
        rowLp.topMargin = (int) (20 * d);
        container.addView(row, rowLp);

        try {
            QrMatrix qr = QrMatrix.encode(pairUrl);
            QrCodeView qrView = new QrCodeView(activity, qr);
            int qrSize = (int) (182 * d);
            LinearLayout.LayoutParams qrLp = new LinearLayout.LayoutParams(qrSize, qrSize);
            qrLp.rightMargin = (int) (24 * d);
            row.addView(qrView, qrLp);
        } catch (Exception ignored) {
        }

        LinearLayout info = new LinearLayout(activity);
        info.setOrientation(LinearLayout.VERTICAL);
        row.addView(info, new LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f));

        int[] steps = {R.string.companion_qr_step1, R.string.companion_qr_step2, R.string.photo_qr_step3};
        for (int i = 0; i < steps.length; i++) {
            TextView step = new TextView(activity);
            step.setText(steps[i]);
            step.setTextColor(i == 0 ? 0xFFFFFFFF : 0xD9FFFFFF);
            step.setTextSize(14.5f);
            step.setTypeface(i == 0 ? medium : regular);
            step.setLineSpacing(3 * d, 1f);
            LinearLayout.LayoutParams slp = new LinearLayout.LayoutParams(
                    ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT);
            if (i > 0) slp.topMargin = (int) (10 * d);
            info.addView(step, slp);
        }

        TextView urlPill = new TextView(activity);
        urlPill.setText(pairUrl);
        urlPill.setTextColor(0xFF8CC2FF);
        urlPill.setTextSize(13.5f);
        urlPill.setTypeface(medium);
        int ph = (int) (12 * d), pv = (int) (7 * d);
        urlPill.setPadding(ph, pv, ph, pv);
        GradientDrawable pillBg = new GradientDrawable();
        pillBg.setColor(0x18FFFFFF);
        pillBg.setCornerRadius(10 * d);
        urlPill.setBackground(pillBg);
        LinearLayout.LayoutParams urlLp = new LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.WRAP_CONTENT, ViewGroup.LayoutParams.WRAP_CONTENT);
        urlLp.topMargin = (int) (16 * d);
        info.addView(urlPill, urlLp);

        TextView closeBtn = new TextView(activity);
        closeBtn.setText(R.string.action_back);
        closeBtn.setGravity(Gravity.CENTER);
        closeBtn.setTextColor(activity.getResources().getColorStateList(R.drawable.pill_text, activity.getTheme()));
        closeBtn.setBackgroundResource(R.drawable.input_row_bg);
        closeBtn.setTextSize(15f);
        closeBtn.setTypeface(medium);
        closeBtn.setFocusable(true);
        closeBtn.setClickable(true);
        closeBtn.setOnClickListener(v -> dialog.dismiss());
        LinearLayout.LayoutParams btnLp = new LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, (int) (46 * d));
        btnLp.topMargin = (int) (22 * d);
        container.addView(closeBtn, btnLp);

        dialog.setContentView(container);
        dialog.setOnDismissListener(di -> server.stop());
        Window w = dialog.getWindow();
        if (w != null) {
            w.setBackgroundDrawable(new ColorDrawable(Color.TRANSPARENT));
            w.setLayout((int) (590 * d), ViewGroup.LayoutParams.WRAP_CONTENT);
            w.setDimAmount(0.72f);
        }
        dialog.show();
        closeBtn.requestFocus();
        return dialog;
    }
}
