<%@ Page Language="C#" AutoEventWireup="true" CodeBehind="issue.aspx.cs" Inherits="LMS.issue" %>

<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd">

<html xmlns="http://www.w3.org/1999/xhtml">
<head runat="server">
    <title></title>
</head>
<body>
    <form id="form1" runat="server">
    <div>
             <center>
            <h2>Issue Book</h2>

                <table>
                        <tr>
                            <td>Book Title:</td>
                            <td>
                                <asp:DropDownList ID="IssueBook" runat="server">
                                </asp:DropDownList>
                            </td>
                        </tr>
                         <tr>
                            <td>Issue Book:</td>
                            <td><asp:TextBox ID="issuedate" runat="server" TextMode="Date"></asp:TextBox></td>   
                        </tr> 
                         <tr>
                            <td>Renew Book:</td>
                            <td><asp:TextBox ID="renewbook" runat="server" TextMode="Date"></asp:TextBox></td>   
                        </tr> 
                         <tr>
                            <td>Return Book:</td>
                            <td><asp:TextBox ID="returnbook" runat="server" TextMode="Date"></asp:TextBox></td>   
                        </tr> 
                        <tr>
                            <td>Total Book:</td>
                            <td><asp:TextBox ID="addtotal" runat="server"></asp:TextBox></td>   
                        </tr>
                         <tr>
                            <td>&nbsp;</td>
                            <td>&nbsp;</td>   
                        </tr> 
                </table>
                <asp:Button ID="Button1" runat="server" Text="Back" 
                    Width="97px" onclick="Button1_Click" />
                <asp:Button ID="Button2" runat="server" Text="Submit" 
                    style="margin-left: 90px" onclick="Button2_Click"/>
            </center>
    </div>
    </form>
</body>
</html>
