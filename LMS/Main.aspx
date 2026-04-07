<%@ Page Language="C#" AutoEventWireup="true" CodeBehind="Main.aspx.cs" Inherits="LMS.Main" %>

<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd">

<html xmlns="http://www.w3.org/1999/xhtml">
<head runat="server">
    <title></title>
</head>
<body>
    <form id="form1" runat="server">
    <center>
        <h2>LIBRARY MANAGEMENT SYSTEM</h2>
        <asp:Button ID="Button1" runat="server" onclick="Button1_Click" 
        Text="VIEW BOOK" />&nbsp;
    <asp:Button ID="Button3" runat="server" Text="VIEW USER" onclick="Button3_Click" />&nbsp;
    <asp:Button ID="Button4" runat="server" Text="VIEW ISSUED BOOK" />&nbsp;
    <asp:Button ID="Button5" runat="server" Text="ISSUE BOOK" onclick="Button5_Click" />&nbsp;
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;
        <br />
        <br />
    <br />
    <asp:Button ID="Button2" runat="server" Text="ADD USER" onclick="Button2_Click" />&nbsp;
    <asp:Button ID="Button6" runat="server" Text="ADD BOOK" onclick="Button6_Click" />&nbsp;
    <asp:Button ID="Button7" runat="server" Text="RETURN BOOK" />&nbsp;
    <asp:Button ID="Button8" runat="server" Text="CREATE/RESET" />&nbsp;
    </center>
    
    </form>
</body>
</html>
